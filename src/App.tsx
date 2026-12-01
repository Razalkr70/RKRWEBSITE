import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { Navbar } from './website/components/layout/Navbar';
import { Footer } from './website/components/layout/Footer';
import { Hero } from './website/components/sections/Hero';
import { TrustStrip } from './website/components/sections/TrustStrip';
import { Services } from './website/components/sections/Services';
import { BusinessProblem } from './website/components/sections/BusinessProblem';
import { Solutions } from './website/components/sections/Solutions';
import { Projects as PublicProjects } from './website/components/sections/Projects';
import { Process } from './website/components/sections/Process';
import { Technology } from './website/components/sections/Technology';
import { Audience } from './website/components/sections/Audience';
import { WhyUs } from './website/components/sections/WhyUs';
import { Contact } from './website/components/sections/Contact';

import PublicSurvey from './website/pages/PublicSurvey';
// Dashboard Imports
import Layout from './portal/components/Layout';
import DashboardHome from './portal/pages/DashboardHome';
import Leads from './portal/pages/Leads';
import LeadDetails from './portal/pages/LeadDetails';
import Tasks from './portal/pages/Tasks';
import TaskDetails from './portal/pages/TaskDetails';
import Login from './portal/pages/Login';
import DashboardProjects from './portal/pages/Projects';
import ProjectDetails from './portal/pages/ProjectDetails';
import Clients from './portal/pages/Clients';
import ClientDetails from './portal/pages/ClientDetails';
import AnalyticsLayout from './portal/pages/analytics/AnalyticsLayout';
import AnalyticsOverview from './portal/pages/analytics/AnalyticsOverview';
import AnalyticsLeads from './portal/pages/analytics/AnalyticsLeads';
import AnalyticsClients from './portal/pages/analytics/AnalyticsClients';
import AnalyticsProjects from './portal/pages/analytics/AnalyticsProjects';
import AnalyticsTasks from './portal/pages/analytics/AnalyticsTasks';
import AnalyticsFinance from './portal/pages/analytics/AnalyticsFinance';
import AnalyticsServices from './portal/pages/analytics/AnalyticsServices';
import AnalyticsQuotations from './portal/pages/analytics/AnalyticsQuotations';
import DashboardServices from './portal/pages/Services';
import ServiceDetails from './portal/pages/ServiceDetails';
import Quotations from './portal/pages/Quotations';
import QuotationDetails from './portal/pages/QuotationDetails';
import FinanceLayout from './portal/pages/finance/FinanceLayout';
import FinanceOverview from './portal/pages/finance/FinanceOverview';
import FinanceInvoices from './portal/pages/finance/FinanceInvoices';
import FinanceInvoiceDetails from './portal/pages/finance/FinanceInvoiceDetails';
import FinancePayments from './portal/pages/finance/FinancePayments';
import FinancePaymentDetails from './portal/pages/finance/FinancePaymentDetails';
import FinanceOutstanding from './portal/pages/finance/FinanceOutstanding';
import FinanceTransactions from './portal/pages/finance/FinanceTransactions';
import FinanceReports from './portal/pages/finance/FinanceReports';
import CommunicationsLayout from './portal/pages/communications/CommunicationsLayout';
import CommunicationsList from './portal/pages/communications/CommunicationsList';
import CommunicationForm from './portal/pages/communications/CommunicationForm';
import CommunicationDetails from './portal/pages/communications/CommunicationDetails';
import FollowUpsList from './portal/pages/communications/FollowUpsList';
import CommunicationTemplates from './portal/pages/communications/CommunicationTemplates';
import ClientAssets from './portal/pages/ClientAssets';
import Settings from './portal/pages/Settings';
import Profile from './portal/pages/Profile';
import Help from './portal/pages/Help';
import Surveys from './portal/pages/Surveys';
import SurveyDetails from './portal/pages/SurveyDetails';
import ReportsLayout from './portal/pages/reports/ReportsLayout';
import ReportsList from './portal/pages/reports/ReportsList';
import ReportBuilder from './portal/pages/reports/ReportBuilder';
import ReportViewer from './portal/pages/reports/ReportViewer';

// Protected Route Component
const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const isAuthenticated = localStorage.getItem('isAuthenticated') === 'true';
  if (!isAuthenticated) {
    return <Navigate to="/admin" replace />;
  }
  return <>{children}</>;
};

const PublicWebsite = () => (
  <div className="min-h-screen">
    <Navbar />
    <main>
      <Hero />
      <TrustStrip />
      <Services />
      <BusinessProblem />
      <Solutions />
      <PublicProjects />
      <Process />
      <Technology />
      <Audience />
      <WhyUs />
      <Contact />
    </main>
    <Footer />
  </div>
);

function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public Website Routes */}
        <Route path="/" element={<PublicWebsite />} />
        <Route path="/survey/:id" element={<PublicSurvey />} />
        
        {/* Dashboard Authentication */}
        <Route path="/admin" element={<Login />} />
        
        {/* Dashboard Protected Routes */}
        <Route path="/dashboard" element={<ProtectedRoute><Layout /></ProtectedRoute>}>
          <Route index element={<DashboardHome />} />
          <Route path="leads" element={<Leads />} />
          <Route path="leads/:id" element={<LeadDetails />} />
          <Route path="clients" element={<Clients />} />
          <Route path="clients/:id" element={<ClientDetails />} />
          <Route path="projects" element={<DashboardProjects />} />
          <Route path="projects/:id" element={<ProjectDetails />} />
          <Route path="tasks" element={<Tasks />} />
          <Route path="tasks/:id" element={<TaskDetails />} />
          <Route path="surveys" element={<Surveys />} />
          <Route path="surveys/:id" element={<SurveyDetails />} />
          <Route path="services" element={<DashboardServices />} />
          <Route path="services/:id" element={<ServiceDetails />} />
          <Route path="quotations" element={<Quotations />} />
          <Route path="quotations/:id" element={<QuotationDetails />} />
          
          <Route path="finance" element={<FinanceLayout />}>
            <Route index element={<FinanceOverview />} />
            <Route path="invoices" element={<FinanceInvoices />} />
            <Route path="invoices/:id" element={<FinanceInvoiceDetails />} />
            <Route path="payments" element={<FinancePayments />} />
            <Route path="payments/:id" element={<FinancePaymentDetails />} />
            <Route path="outstanding" element={<FinanceOutstanding />} />
            <Route path="transactions" element={<FinanceTransactions />} />
            <Route path="reports" element={<FinanceReports />} />
          </Route>

          <Route path="analytics" element={<AnalyticsLayout />}>
            <Route index element={<AnalyticsOverview />} />
            <Route path="leads" element={<AnalyticsLeads />} />
            <Route path="clients" element={<AnalyticsClients />} />
            <Route path="projects" element={<AnalyticsProjects />} />
            <Route path="tasks" element={<AnalyticsTasks />} />
            <Route path="finance" element={<AnalyticsFinance />} />
            <Route path="services" element={<AnalyticsServices />} />
            <Route path="quotations" element={<AnalyticsQuotations />} />
          </Route>
          
          <Route path="reports" element={<ReportsLayout />}>
            <Route index element={<ReportsList />} />
            <Route path="create" element={<ReportBuilder />} />
            <Route path=":id" element={<ReportViewer />} />
          </Route>
          
          <Route path="communications" element={<CommunicationsLayout />}>
            <Route index element={<CommunicationsList />} />
            <Route path="add" element={<CommunicationForm />} />
            <Route path="templates" element={<CommunicationTemplates />} />
            <Route path="follow-ups" element={<FollowUpsList />} />
            <Route path=":id" element={<CommunicationDetails />} />
            <Route path=":id/edit" element={<CommunicationForm />} />
          </Route>
          <Route path="assets" element={<ClientAssets />} />
          <Route path="settings" element={<Settings />} />
          <Route path="help" element={<Help />} />
          <Route path="profile" element={<Profile />} />
        </Route>
        
        {/* Catch-all */}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
