import React from 'react';
import { CloudSun, Calendar, Clock } from 'lucide-react';

const WeatherWidget = ({ temp, timestamp }) => {
    return (
        <div className="flex items-center gap-6 rounded-2xl border border-white/10 bg-white/5 px-6 py-3 backdrop-blur-md">
            <div className="flex items-center gap-3 border-r border-white/10 pr-6">
                <div className="rounded-full bg-yellow-500/10 p-2 text-yellow-500">
                    <CloudSun className="h-5 w-5" />
                </div>
                <div>
                    <p className="text-xs text-muted-foreground">External Temp</p>
                    <p className="font-bold">{temp !== null ? `${temp}°C` : '--'}</p>
                </div>
            </div>

            <div className="flex items-center gap-3">
                <div className="rounded-full bg-blue-500/10 p-2 text-blue-500">
                    <Clock className="h-5 w-5" />
                </div>
                <div>
                    <p className="text-xs text-muted-foreground">System Time</p>
                    <p className="font-medium">{timestamp || '--:--'}</p>
                </div>
            </div>
        </div>
    );
};

export default WeatherWidget;
