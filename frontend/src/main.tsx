import React from 'react';import{createRoot}from'react-dom/client';import Site from './components/Site';import AdminPortal from './components/AdminPortal';import'./style.css';import'./admin-portal.css';
function App(){return location.pathname.startsWith('/login')||location.pathname.startsWith('/dashboard')?<AdminPortal/>:<Site/>}
createRoot(document.getElementById('root')!).render(<React.StrictMode><App/></React.StrictMode>);//comment
