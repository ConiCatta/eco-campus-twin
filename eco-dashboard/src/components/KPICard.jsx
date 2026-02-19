import React from 'react';
import { LucideIcon } from 'lucide-react';

const KPICard = ({ title, value, unit, icon: Icon, color = "text-primary" }) => {
    return (
        <div className="relative overflow-hidden rounded-2xl border border-white/10 bg-white/5 p-6 backdrop-blur-md transition-transform hover:scale-105">
            <div className="absolute -right-6 -top-6 h-24 w-24 rounded-full bg-gradient-to-br from-white/10 to-transparent blur-xl" />

            <div className="flex items-center justify-between">
                <div>
                    <p className="text-sm font-medium text-muted-foreground">{title}</p>
                    <div className="mt-2 flex items-baseline gap-1">
                        <span className="text-3xl font-bold tracking-tight text-foreground">{value}</span>
                        {unit && <span className="text-sm text-muted-foreground">{unit}</span>}
                    </div>
                </div>
                <div className={`rounded-xl bg-white/5 p-3 ${color}`}>
                    <Icon className="h-6 w-6" />
                </div>
            </div>
        </div>
    );
};

export default KPICard;
