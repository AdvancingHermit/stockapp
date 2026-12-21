// Apperently cant use enums because they dont exist in js (WHY?)
//export enum DatagridCellType {Text, Amount}
export const DatagridCellType = {
  Text: "Text",
  Amount: "Amount",
} as const;
export type DatagridCellType = (typeof DatagridCellType)[keyof typeof DatagridCellType];

type DatagridBinding<T> = {
    propertyBinding: keyof T
    cellType: DatagridCellType
}

type DatagridColumn<T> = {
    header: string
    binding: DatagridBinding<T>
}

type DatagridCellProps = {
    value: unknown
    cellType: DatagridCellType
}
const DatagridCell = ({ value, cellType }: DatagridCellProps) => {
    switch (cellType){
        case DatagridCellType.Text:
            return <td style={{textAlign: "left"}} >{String(value)}</td>
        case DatagridCellType.Amount:
            if (typeof value !== "number")
                throw new Error("Value isnt a number")
            return <td style={{textAlign: "right"}} >{value.toFixed(2)}</td>
    }
};

type DatagridRowProps<T> = {
    item: T
    bindings: DatagridBinding<T>[]
}
const DatagridRow = <T extends object>({ item, bindings }: DatagridRowProps<T>) => {
  return (
    <tr>
        {bindings.map((binding) =>
            (<DatagridCell key={String(binding)} value={item[binding.propertyBinding] ?? ""} cellType={binding.cellType}/>)
        )}
    </tr>
  );
};

type DatagridProps<T> = {
    items: T[]
    columns: DatagridColumn<T>[];
}
export const Datagrid = <T extends object>({ items, columns }: DatagridProps<T>) => {
    let bindings: DatagridBinding<T>[] = []
    for (let i = 0; i < columns.length; i++){
        bindings.push(columns[i].binding)
    }

    return (
    <table><tbody>
        {items.map((item, index) => (
            <DatagridRow key={index} item={item} bindings={bindings} />
        ))}
    </tbody></table>
    );
};