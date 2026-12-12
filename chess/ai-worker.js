import {bestMove} from './engine.js';
self.onmessage=e=>{const {S,level,id}=e.data;const m=bestMove(S,level);self.postMessage({id,m})};
