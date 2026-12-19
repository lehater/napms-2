import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import App from './App'
import PolicyRule from './PolicyRule'
import PolicyRules from './PolicyRules'
import { DemoProfile, useDemoProfile } from './DemoProfile'
import { FormDrafts } from './FormDrafts'
import BusinessProcesses from './BusinessProcesses'
import { ApplicationCatalog, DeploymentCatalog, ResourceCatalog } from './Catalogs'
import NotFound from './NotFound'
import Workbench from './Workbench'
import './index.css'
import { Shell } from './Shell'
function Layout() {
 const profile = useDemoProfile()
 return <FormDrafts key={profile.actor}><Shell><div><Routes>
  <Route path="/" element={<Navigate to="/business-processes" replace />} />
  <Route path="/business-processes/*" element={<BusinessProcesses />} />
  <Route path="/applications/*" element={<ApplicationCatalog />} />
  <Route path="/deployments/*" element={<DeploymentCatalog />} />
  <Route path="/resources/*" element={<ResourceCatalog />} />
  <Route path="/policy-rules" element={<PolicyRules />} />
  <Route path="/policy-rules/:ruleId" element={<PolicyRule />} />
  <Route path="/access-requests/*" element={<App />} />
  <Route path="/workbench/compare" element={<Workbench />} />
  <Route path="*" element={<NotFound />} />
 </Routes></div></Shell></FormDrafts>
}
createRoot(document.getElementById('root')!).render(<StrictMode><BrowserRouter><DemoProfile><Routes>
  <Route path="*" element={<Layout />} />
</Routes></DemoProfile></BrowserRouter></StrictMode>)
