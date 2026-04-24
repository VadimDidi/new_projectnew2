import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import { TableProvider } from "./contexts/TableContext";
import Metriccategory from "./pages/Metriccategory";
import Model from "./pages/Model";
import Project from "./pages/Project";
import Dataset from "./pages/Dataset";
import Datashape from "./pages/Datashape";
import Feature from "./pages/Feature";
import Configuration from "./pages/Configuration";
import Confparam from "./pages/Confparam";
import Tool from "./pages/Tool";
import Legalrequirement from "./pages/Legalrequirement";
import Metric from "./pages/Metric";
import Assessmentelement from "./pages/Assessmentelement";
import Element from "./pages/Element";
import Measure from "./pages/Measure";
import Observation from "./pages/Observation";
import Evaluation from "./pages/Evaluation";
import Direct from "./pages/Direct";
import Derived from "./pages/Derived";

function App() {
  return (
    <TableProvider>
      <div className="app-container">
        <main className="app-main">
          <Routes>
            <Route path="/metriccategory" element={<Metriccategory />} />
            <Route path="/model" element={<Model />} />
            <Route path="/project" element={<Project />} />
            <Route path="/dataset" element={<Dataset />} />
            <Route path="/datashape" element={<Datashape />} />
            <Route path="/feature" element={<Feature />} />
            <Route path="/configuration" element={<Configuration />} />
            <Route path="/confparam" element={<Confparam />} />
            <Route path="/tool" element={<Tool />} />
            <Route path="/legalrequirement" element={<Legalrequirement />} />
            <Route path="/metric" element={<Metric />} />
            <Route path="/assessmentelement" element={<Assessmentelement />} />
            <Route path="/element" element={<Element />} />
            <Route path="/measure" element={<Measure />} />
            <Route path="/observation" element={<Observation />} />
            <Route path="/evaluation" element={<Evaluation />} />
            <Route path="/direct" element={<Direct />} />
            <Route path="/derived" element={<Derived />} />
            <Route path="/" element={<Navigate to="/metriccategory" replace />} />
            <Route path="*" element={<Navigate to="/metriccategory" replace />} />
          </Routes>
        </main>
      </div>
    </TableProvider>
  );
}
export default App;
