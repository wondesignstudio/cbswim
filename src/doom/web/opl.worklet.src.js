import * as O from '../three-doom/src/i_oplmusic.js';
O.OPL_InitMusic(sampleRate);
class P extends AudioWorkletProcessor{constructor(){super();this.port.onmessage=e=>{const m=e.data;if(m.g)O.OPL_LoadGenmidi(m.g);else if(m.s)O.I_OPL_RegisterSong(m.s);else[v=>O.OPL_SetMusicVolume(v),()=>O.I_OPL_PauseSong(),()=>O.I_OPL_ResumeSong(),v=>O.I_OPL_PlaySong(v),()=>O.I_OPL_StopSong()][m.c](m.v)}}
process(_,o){const b=o[0];O.I_OPL_FillBuffer(b[0],b[0].length);for(let i=1;i<b.length;i++)b[i].set(b[0]);return true}}
registerProcessor('opl',P);
