import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Leaf, Zap, DollarSign, RefreshCw } from 'lucide-react';
import Sidebar from './components/Sidebar';
import KPICard from './components/KPICard';
import RoomCard from './components/RoomCard';
import WeatherWidget from './components/WeatherWidget';

const API_URL = "http://localhost:8000/api/simulate";

function App() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [simulateWeekend, setSimulateWeekend] = useState(false);
  const [currentTime, setCurrentTime] = useState(null);

  const fetchData = async () => {
    try {
      const response = await axios.post(API_URL, {
        force_empty: simulateWeekend,
        use_manual_time: false // We can add manual time slider later if needed
      });
      setData(response.data);
      setCurrentTime(response.data.timestamp);
    } catch (error) {
      console.error("Error fetching simulation data:", error);
    } finally {
      setLoading(false);
    }
  };

  // Poll API every 2 seconds
  useEffect(() => {
    fetchData(); // Initial fetch
    const interval = setInterval(fetchData, 2000);
    return () => clearInterval(interval);
  }, [simulateWeekend]); // Re-fetch immediately on toggle change

  return (
    <div className="min-h-screen bg-background text-foreground">
      <Sidebar />

      <main className="pl-64">
        <div className="p-8">
          {/* Top Bar */}
          <div className="mb-8 flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold tracking-tight">Eco-Campus Dashboard</h1>
              <p className="text-muted-foreground">Real-time Digital Twin & Energy Management</p>
            </div>

            <div className="flex items-center gap-4">
              {/* Controls */}
              <div className="flex items-center gap-3 rounded-xl border border-white/10 bg-white/5 px-4 py-2">
                <span className="text-sm font-medium">Scenario:</span>
                <button
                  onClick={() => setSimulateWeekend(!simulateWeekend)}
                  className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 focus:ring-offset-background ${simulateWeekend ? 'bg-primary' : 'bg-white/20'}`}
                >
                  <span className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${simulateWeekend ? 'translate-x-6' : 'translate-x-1'}`} />
                </button>
                <span className="text-xs text-muted-foreground">{simulateWeekend ? 'Weekend / Empty' : 'Live / Active'}</span>
              </div>

              <WeatherWidget temp={data?.external_temp} timestamp={currentTime} />
            </div>
          </div>

          {/* KPI Grid */}
          <div className="mb-8 grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-4">
            <KPICard
              title="Energy Saved"
              value={data ? `${data.saved_pct.toFixed(1)}%` : '--'}
              icon={Zap}
              color="text-yellow-400"
            />
            <KPICard
              title="CO₂ Avoided"
              value={data ? data.co2_saved : '--'}
              unit="kg"
              icon={Leaf}
              color="text-emerald-400"
            />
            <KPICard
              title="Cost Savings"
              value={data ? data.cost_saved : '--'}
              unit="€"
              icon={DollarSign}
              color="text-blue-400"
            />
            <KPICard
              title="Current Load"
              value={data ? data.total_energy : '--'}
              unit="kWh"
              icon={ActivityIcon}
              color="text-purple-400"
            />
          </div>

          {/* Room Configuration */}
          <div className="mb-6 flex items-center justify-between">
            <h2 className="text-xl font-semibold">Live Room Status</h2>
            <div className="flex gap-2">
              <span className="flex items-center gap-1.5 text-xs text-emerald-400 bg-emerald-400/10 px-2 py-1 rounded-md border border-emerald-400/20">
                <span className="h-1.5 w-1.5 rounded-full bg-emerald-400"></span> HVAC Optimized
              </span>
            </div>
          </div>

          {loading ? (
            <div className="flex h-64 items-center justify-center">
              <RefreshCw className="h-8 w-8 animate-spin text-primary" />
            </div>
          ) : (
            <div className="grid grid-cols-1 gap-6 md:grid-cols-2 xl:grid-cols-3">
              {data?.rooms.map((room) => (
                <RoomCard key={room.id} room={room} />
              ))}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

// Simple Helper for the icon in the 4th card since I forgot to import it at top
const ActivityIcon = ({ className }) => (
  <svg className={className} xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2" /></svg>
)

export default App;
