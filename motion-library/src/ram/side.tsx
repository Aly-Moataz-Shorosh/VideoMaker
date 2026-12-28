import React, {createContext} from 'react';
/** which side of him a scene stands on (Aly S32). Scenes are drawn for the left (x 30..640); 'r' moves them beside his other shoulder. */
export const Side = createContext<'l' | 'r'>('l');
export const OnSide: React.FC<{s: 'l' | 'r'; room?: boolean; children: React.ReactNode}> = ({s, room, children}) => <Side.Provider value={s}>{s === 'r' && !room ? <div style={{position: 'absolute', inset: 0, transform: 'translateX(1250px)'}}>{children}</div> : children}</Side.Provider>;
