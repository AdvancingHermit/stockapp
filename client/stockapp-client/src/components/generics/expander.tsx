import { useState } from 'react'
import type { ReactNode } from 'react'

type ExpanderProps = {
    header: string
    children: ReactNode
}

function Expander({ header, children }: ExpanderProps){
    const [expand, setExpand] = useState(false)

    return (
        <div className="Expander" >
            <button onClick={() => setExpand(!expand)}>{header}</button>
            {expand && children}
        </div>
    );
};

export default Expander;