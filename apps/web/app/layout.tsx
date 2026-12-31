import type { Metadata } from "next";
import "./globals.css";
export const metadata:Metadata={title:"CareerIQ AI — Career Intelligence",description:"Understand the market. Build your skills. Predict your career."};
export default function Layout({children}:{children:React.ReactNode}) {return <html lang="en"><body>{children}</body></html>}
