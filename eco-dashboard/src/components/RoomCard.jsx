import React from 'react';
import { Users, Thermometer, Info } from 'lucide-react';

const RoomCard = ({ room }) => {
    // room: { id, name, capacity, occupancy, hvac_status, reason, temperature }

    const isHvacOn = room.hvac_status === "ON";
    const statusColor = isHvacOn ? "bg-red-500/10 border-red-500/20 text-red-400" : "bg-emerald-500/10 border-emerald-500/20 text-emerald-400";
    const statusDot = isHvacOn ? "bg-red-500" : "bg-emerald-500";

    return (
        <div className="group relative overflow-hidden rounded-2xl border border-white/10 bg-white/5 p-5 backdrop-blur-md transition-all hover:border-primary/20 hover:bg-white/10">

            {/* Header */}
            <div className="flex items-center justify-between">
                <h3 className="font-semibold text-foreground">{room.name}</h3>
                <div className={`flex items-center gap-2 rounded-full border px-2.5 py-0.5 text-xs font-medium ${statusColor}`}>
                    <span className={`h-1.5 w-1.5 rounded-full ${statusDot}`} />
                    HVAC {room.hvac_status}
                </div>
            </div>

            {/* Metrics */}
            <div className="mt-4 grid grid-cols-2 gap-4">
                {/* Occupancy */}
                <div className="flex flex-col gap-1">
                    <span className="flex items-center gap-1.5 text-xs text-muted-foreground">
                        <Users className="h-3.5 w-3.5" /> Occupancy
                    </span>
                    <div className="flex items-baseline gap-1">
                        <span className="text-lg font-bold text-foreground">{room.occupancy}</span>
                        <span className="text-xs text-muted-foreground">/ {room.capacity}</span>
                    </div>
                    <div className="h-1.5 w-full overflow-hidden rounded-full bg-white/10">
                        <div
                            className="h-full rounded-full bg-primary transition-all duration-500"
                            style={{ width: `${(room.occupancy / room.capacity) * 100}%` }}
                        />
                    </div>
                </div>

                {/* Temperature */}
                <div className="flex flex-col gap-1">
                    <span className="flex items-center gap-1.5 text-xs text-muted-foreground">
                        <Thermometer className="h-3.5 w-3.5" /> Temp
                    </span>
                    <span className="text-lg font-bold text-foreground">{room.temperature}°C</span>
                </div>
            </div>

            {/* Footer / Reason */}
            <div className="mt-4 flex items-start gap-2 rounded-lg bg-white/5 p-2 text-xs text-muted-foreground">
                <Info className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />
                {room.reason}
            </div>
        </div>
    );
};

export default RoomCard;
