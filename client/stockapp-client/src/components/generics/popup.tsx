import type { ReactNode } from 'react'
import styles from './popup.module.css'

type PopupProps = {
    showPopup: boolean
    closePopup: () => void
    children: ReactNode
}

function Popup({showPopup, closePopup, children}: PopupProps){
  if (!showPopup) {return null}
  return (
    <div className={styles.Popup} >
        <button onClick={closePopup}>close</button>
        {children}
    </div>
  );
};

export default Popup;