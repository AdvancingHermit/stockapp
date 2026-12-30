import styles from './datagrid.module.css'
// Apperently cant use enums because they dont exist in js (WHY?)
//export enum DatagridCellType {Text, Amount}
export const DatagridCellType = {
    Text: "Text",
    Amount: "Amount",
    Percentage: "Percentage",
    Button: "Button"
} as const;
export type DatagridCellType = (typeof DatagridCellType)[keyof typeof DatagridCellType];

export type DatagridBinding<T> =
    {
      cellType: typeof DatagridCellType.Text
      propertyBinding: keyof T
    }
    | {
      cellType: typeof DatagridCellType.Amount
      propertyBinding: keyof T
      shouldSignColor?: boolean
    }
    | {
      cellType: typeof DatagridCellType.Percentage
      propertyBinding: keyof T
      shouldSignColor?: boolean
    }
    | {
      cellType: typeof DatagridCellType.Button
      label: string
      onClick: (item: T) => void
    }
    
export type DatagridColumn<T> = {
    header: string;
    binding: DatagridBinding<T>;
};

type DatagridCellProps<T> = {
    item: T
    binding: DatagridBinding<T>
}

function getSign(num: number) : string | undefined {
    if (num == 0)
        return undefined
    if (num > 0)
        return "positive"
    return "negative"
}

const DatagridCell = <T extends object>({ item, binding }: DatagridCellProps<T>) => {
    switch (binding.cellType){
        case DatagridCellType.Text:
            return <td className={styles.DatagridCell} >{String(item[binding.propertyBinding] ?? "")}</td>

        case DatagridCellType.Amount:
            const value = item[binding.propertyBinding];
            if (typeof value !== "number")
                throw new Error("Value isnt a number")
            return <td className={styles.DatagridAmountCell} sign={binding.shouldSignColor ? getSign(value) : undefined} >{value.toFixed(2)}</td>
        
        case DatagridCellType.Percentage:
            const percentageFloat = item[binding.propertyBinding];
            if (typeof percentageFloat !== "number")
                throw new Error("Value isnt a number")
            const percentageString: string = (percentageFloat * 100).toFixed(2) + "%"
            return <td className={styles.DatagridAmountCell} sign={binding.shouldSignColor ? getSign(percentageFloat) : undefined} >{percentageString}</td>

        case DatagridCellType.Button:
            return <td className={styles.DatagridCell}><button type="button" onClick={() => binding.onClick(item)}> {binding.label}</button></td>
    }
};

type DatagridRowProps<T> = {
    item: T
    bindings: DatagridBinding<T>[]
    rowNo: number
}
const DatagridRow = <T extends object>({ item, bindings, rowNo }: DatagridRowProps<T>) => {
  return (
    <tr className={styles.DatagridRow}>
        {bindings.map((binding, index) =>
            (<DatagridCell key={`row_${rowNo}_${index}`} item={item} binding={binding}/>)
        )}
    </tr>
  );
};

type DatagridProps<T> = {
    items: T[]
    columns: DatagridColumn<T>[]
    id: number
}
export const Datagrid = <T extends object>({ items, columns, id }: DatagridProps<T>) => {
    let bindings: DatagridBinding<T>[] = []
    let headers: string[] = []
    for (let i = 0; i < columns.length; i++){
        bindings.push(columns[i].binding)
        headers.push(columns[i].header)
    }

    return (
    <table className={styles.Datagrid}>
        <thead><tr>
        {headers.map((header, index) =>(
            <th className={styles.DatagridHeaderCell} key={`portfolio_${id}_header_${index.toString()}`}>{header}</th>
        ))}
        </tr></thead>
        
        <tbody>
        {items.map((item, index) => (
            <DatagridRow key={index} item={item} bindings={bindings} rowNo={index} />
        ))}
        </tbody>
    </table>
    );
};