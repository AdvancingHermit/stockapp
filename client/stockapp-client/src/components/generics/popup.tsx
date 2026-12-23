import type { ReactNode } from 'react'

type PopupProps = {
    showPopup: boolean
    closePopup: () => void
    children: ReactNode
}

function Popup({showPopup, closePopup, children}: PopupProps){
  if (!showPopup) {return null}
  return (
    <div className="Popup" >
        <button onClick={closePopup}>close</button>
        {children}
    </div>
  );
};

export default Popup;