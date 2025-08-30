import React from "react";
import ff from "./ff.png";
import iitd from "./iitd.png";
 // Ensure you have this file for styling

function Header() {
  return (
    <header className="header">
      <img src={ff} className="App-logo_left" alt="ff" />
      <h1 className="title">Sanrachna Prahari</h1>
      <img src={iitd} className="App-logo_right" alt="iitd" />
    </header>
  );
}

export default Header;
