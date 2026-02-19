import React from 'react';
import { LayoutDashboard, Zap, Settings, Activity } from 'lucide-react';

const Sidebar = () => {
    return (
        <aside className="fixed left-0 top-0 z-40 h-screen w-64 border-r border-white/10 bg-background/50 backdrop-blur-xl">
            <div className="flex h-full flex-col">
                {/* Logo */}
                <div className="flex items-center gap-3 border-b border-white/10 px-6 py-6">
                    <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary/20 text-primary">
                        <Zap className="h-5 w-5" />
                    </div>
                    <span className="text-lg font-bold tracking-tight">EcoTwin<span className="text-primary">.ai</span></span>
                </div>

                {/* Nav */}
                <nav className="flex-1 space-y-1 px-4 py-6">
                    <NavItem icon={LayoutDashboard} label="Dashboard" active />
                    <NavItem icon={Activity} label="Analytics" />
                    <NavItem icon={Settings} label="Settings" />
                </nav>

                {/* Footer */}
                <div className="border-t border-white/10 p-4">
                    <div className="rounded-xl bg-gradient-to-br from-primary/20 to-primary/5 p-4">
                        <p className="text-xs font-medium text-primary-foreground">System Status</p>
                        <div className="mt-2 flex items-center gap-2">
                            <span className="relative flex h-2 w-2">
                                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400 opacity-75"></span>
                                <span className="relative inline-flex h-2 w-2 rounded-full bg-emerald-500"></span>
                            </span>
                            <span className="text-xs text-muted-foreground">Connected</span>
                        </div>
                    </div>
                </div>
            </div>
        </aside>
    );
};

const NavItem = ({ icon: Icon, label, active }) => (
    <button className={`flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-colors ${active ? 'bg-primary/10 text-primary' : 'text-muted-foreground hover:bg-white/5 hover:text-foreground'}`}>
        <Icon className="h-4 w-4" />
        {label}
    </button>
);

export default Sidebar;
