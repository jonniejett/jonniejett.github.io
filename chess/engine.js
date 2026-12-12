// Kingdom Chess rules engine + AI. Squares 0..63, index = rank*8 + file, rank 0 = White's back rank.
// Pieces: 'PNBRQK' white, 'pnbrqk' black, '' empty.
export const START='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1';
export function fromFEN(fen){const [pos,turn,cas,ep,half,full]=fen.split(' ');const b=new Array(64).fill('');let r=7,f=0;
  for(const ch of pos){if(ch==='/'){r--;f=0}else if(/\d/.test(ch))f+=+ch;else{b[r*8+f]=ch;f++}}
  return{b,turn,castle:{K:cas.includes('K'),Q:cas.includes('Q'),k:cas.includes('k'),q:cas.includes('q')},ep:ep==='-'?-1:sqIdx(ep),half:+half||0,full:+full||1}}
export const sqName=s=>'abcdefgh'[s&7]+((s>>3)+1);
export const sqIdx=n=>(+n[1]-1)*8+'abcdefgh'.indexOf(n[0]);
export const colorOf=p=>p?(p===p.toUpperCase()?'w':'b'):null;
export const typeOf=p=>p.toLowerCase();
const KN=[[1,2],[2,1],[-1,2],[-2,1],[1,-2],[2,-1],[-1,-2],[-2,-1]],KG=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]];
const DIAG=[[1,1],[1,-1],[-1,1],[-1,-1]],ORTH=[[1,0],[-1,0],[0,1],[0,-1]];
function on(f,r){return f>=0&&f<8&&r>=0&&r<8}
export function attacked(S,sq,by){const b=S.b,f=sq&7,r=sq>>3;
  const pr=by==='w'?r-1:r+1,P=by==='w'?'P':'p';for(const df of[-1,1])if(on(f+df,pr)&&b[pr*8+f+df]===P)return true;
  const N=by==='w'?'N':'n';for(const[df,dr]of KN)if(on(f+df,r+dr)&&b[(r+dr)*8+f+df]===N)return true;
  const K=by==='w'?'K':'k';for(const[df,dr]of KG)if(on(f+df,r+dr)&&b[(r+dr)*8+f+df]===K)return true;
  const B=by==='w'?'B':'b',R=by==='w'?'R':'r',Q=by==='w'?'Q':'q';
  for(const[df,dr]of DIAG){let x=f+df,y=r+dr;while(on(x,y)){const p=b[y*8+x];if(p){if(p===B||p===Q)return true;break}x+=df;y+=dr}}
  for(const[df,dr]of ORTH){let x=f+df,y=r+dr;while(on(x,y)){const p=b[y*8+x];if(p){if(p===R||p===Q)return true;break}x+=df;y+=dr}}
  return false}
export function kingSq(S,c){const K=c==='w'?'K':'k';return S.b.indexOf(K)}
export function inCheck(S,c=S.turn){return attacked(S,kingSq(S,c),c==='w'?'b':'w')}
export function pseudo(S,capsOnly=false){const b=S.b,me=S.turn,mv=[];
  const add=(from,to,fl)=>{const cap=b[to];if(capsOnly&&!cap&&fl!=='ep')return;mv.push({from,to,piece:b[from],cap:fl==='ep'?(me==='w'?'p':'P'):cap,flag:fl||''})};
  for(let s=0;s<64;s++){const p=b[s];if(!p||colorOf(p)!==me)continue;const t=typeOf(p),f=s&7,r=s>>3;
    if(t==='p'){const d=me==='w'?1:-1,last=me==='w'?7:0,start=me==='w'?1:6;const one=s+8*d;
      if(on(f,r+d)&&!b[one]){if(r+d===last){for(const pr of'qrbn')mv.push({from:s,to:one,piece:p,cap:'',flag:'promo',promo:pr})}else if(!capsOnly){add(s,one);if(r===start&&!b[one+8*d])add(s,one+8*d,'double')}}
      for(const df of[-1,1]){if(!on(f+df,r+d))continue;const to=(r+d)*8+f+df;
        if(b[to]&&colorOf(b[to])!==me){if(r+d===last){for(const pr of'qrbn')mv.push({from:s,to,piece:p,cap:b[to],flag:'promo',promo:pr})}else add(s,to)}
        else if(to===S.ep)add(s,to,'ep')}}
    else if(t==='n'||t==='k'){for(const[df,dr]of(t==='n'?KN:KG)){if(!on(f+df,r+dr))continue;const to=(r+dr)*8+f+df;if(!b[to]||colorOf(b[to])!==me)add(s,to)}
      if(t==='k'&&!capsOnly){const opp=me==='w'?'b':'w',base=me==='w'?0:56,cr=me==='w'?[S.castle.K,S.castle.Q]:[S.castle.k,S.castle.q];
        if(s===base+4&&!attacked(S,s,opp)){
          if(cr[0]&&!b[base+5]&&!b[base+6]&&!attacked(S,base+5,opp)&&!attacked(S,base+6,opp))mv.push({from:s,to:base+6,piece:p,cap:'',flag:'castleK'});
          if(cr[1]&&!b[base+3]&&!b[base+2]&&!b[base+1]&&!attacked(S,base+3,opp)&&!attacked(S,base+2,opp))mv.push({from:s,to:base+2,piece:p,cap:'',flag:'castleQ'})}}}
    else{const dirs=t==='b'?DIAG:t==='r'?ORTH:DIAG.concat(ORTH);
      for(const[df,dr]of dirs){let x=f+df,y=r+dr;while(on(x,y)){const to=y*8+x;if(b[to]){if(colorOf(b[to])!==me)add(s,to);break}add(s,to);x+=df;y+=dr}}}}
  return mv}
export function make(S,m){const b=S.b.slice(),me=S.turn,d=me==='w'?1:-1;b[m.to]=m.flag==='promo'?(me==='w'?m.promo.toUpperCase():m.promo):b[m.from];b[m.from]='';
  if(m.flag==='ep')b[m.to-8*d]='';
  if(m.flag==='castleK'){b[m.to-1]=b[m.to+1];b[m.to+1]=''}if(m.flag==='castleQ'){b[m.to+1]=b[m.to-2];b[m.to-2]=''}
  const c={...S.castle};const t=typeOf(m.piece);if(t==='k'){if(me==='w'){c.K=c.Q=false}else{c.k=c.q=false}}
  for(const s of[m.from,m.to]){if(s===0)c.Q=false;if(s===7)c.K=false;if(s===56)c.q=false;if(s===63)c.k=false}
  return{b,turn:me==='w'?'b':'w',castle:c,ep:m.flag==='double'?m.from+8*d:-1,half:(t==='p'||m.cap)?0:S.half+1,full:S.full+(me==='b'?1:0)}}
export function legal(S,capsOnly=false){const me=S.turn,opp=me==='w'?'b':'w';return pseudo(S,capsOnly).filter(m=>{const n=make(S,m);return!attacked(n,kingSq(n,me),opp)})}
export function posKey(S){return S.b.map(p=>p||'.').join('')+S.turn+(S.castle.K?'K':'')+(S.castle.Q?'Q':'')+(S.castle.k?'k':'')+(S.castle.q?'q':'')+S.ep}
export function insufficient(S){const ps=S.b.filter(p=>p&&typeOf(p)!=='k');if(!ps.length)return true;if(ps.length===1&&'nb'.includes(typeOf(ps[0])))return true;return false}
// result: null or {over:true, winner:'w'|'b'|null, reason}
export function status(S,history){const ms=legal(S);if(!ms.length)return inCheck(S)?{over:true,winner:S.turn==='w'?'b':'w',reason:'Checkmate'}:{over:true,winner:null,reason:'Stalemate'};
  if(insufficient(S))return{over:true,winner:null,reason:'Not enough pieces to checkmate'};if(S.half>=100)return{over:true,winner:null,reason:'50-move rule'};
  if(history){const k=posKey(S);let n=0;for(const h of history)if(h===k)n++;if(n>=3)return{over:true,winner:null,reason:'Same position 3 times'}}return null}
export function san(S,m){const t=typeOf(m.piece);if(m.flag==='castleK')return'O-O';if(m.flag==='castleQ')return'O-O-O';
  let s=t==='p'?(m.cap?'abcdefgh'[m.from&7]:''):t.toUpperCase();if(m.cap)s+='x';s+=sqName(m.to);if(m.flag==='promo')s+='='+m.promo.toUpperCase();
  const n=make(S,m);if(inCheck(n))s+=legal(n).length?'+':'#';return s}

// ---------- AI ----------
const VAL={p:100,n:320,b:330,r:500,q:900,k:0};
const PST={p:[0,0,0,0,0,0,0,0,50,50,50,50,50,50,50,50,10,10,20,30,30,20,10,10,5,5,10,25,25,10,5,5,0,0,0,20,20,0,0,0,5,-5,-10,0,0,-10,-5,5,5,10,10,-20,-20,10,10,5,0,0,0,0,0,0,0,0],
  n:[-50,-40,-30,-30,-30,-30,-40,-50,-40,-20,0,0,0,0,-20,-40,-30,0,10,15,15,10,0,-30,-30,5,15,20,20,15,5,-30,-30,0,15,20,20,15,0,-30,-30,5,10,15,15,10,5,-30,-40,-20,0,5,5,0,-20,-40,-50,-40,-30,-30,-30,-30,-40,-50],
  b:[-20,-10,-10,-10,-10,-10,-10,-20,-10,0,0,0,0,0,0,-10,-10,0,5,10,10,5,0,-10,-10,5,5,10,10,5,5,-10,-10,0,10,10,10,10,0,-10,-10,10,10,10,10,10,10,-10,-10,5,0,0,0,0,5,-10,-20,-10,-10,-10,-10,-10,-10,-20],
  r:[0,0,0,0,0,0,0,0,5,10,10,10,10,10,10,5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,0,0,0,5,5,0,0,0],
  q:[-20,-10,-10,-5,-5,-10,-10,-20,-10,0,0,0,0,0,0,-10,-10,0,5,5,5,5,0,-10,-5,0,5,5,5,5,0,-5,0,0,5,5,5,5,0,-5,-10,5,5,5,5,5,0,-10,-10,0,5,0,0,0,0,-10,-20,-10,-10,-5,-5,-10,-10,-20],
  k:[-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-20,-30,-30,-40,-40,-30,-30,-20,-10,-20,-20,-20,-20,-20,-20,-10,20,20,0,0,0,0,20,20,20,30,10,0,0,10,30,20],
  ke:[-50,-40,-30,-20,-20,-30,-40,-50,-30,-20,-10,0,0,-10,-20,-30,-30,-10,20,30,30,20,-10,-30,-30,-10,30,40,40,30,-10,-30,-30,-10,30,40,40,30,-10,-30,-30,-10,20,30,30,20,-10,-30,-30,-30,0,0,0,0,-30,-30,-50,-30,-30,-30,-30,-30,-30,-50]};
export function evaluate(S){let s=0,mat=0;for(let i=0;i<64;i++){const p=S.b[i];if(p&&typeOf(p)!=='k'&&typeOf(p)!=='p')mat+=VAL[typeOf(p)]}const end=mat<2600;
  for(let i=0;i<64;i++){const p=S.b[i];if(!p)continue;const t=typeOf(p),w=p!==t,f=i&7,r=i>>3;const idx=w?(7-r)*8+f:r*8+f;const tab=t==='k'&&end?PST.ke:PST[t];const v=VAL[t]+tab[idx];s+=w?v:-v}
  return S.turn==='w'?s:-s}
const MATE=100000;
function order(ms){for(const m of ms)m.o=(m.cap?10*VAL[typeOf(m.cap)]-VAL[typeOf(m.piece)]+1000:0)+(m.flag==='promo'?VAL[m.promo]+2000:0);ms.sort((a,b)=>b.o-a.o);return ms}
let nodes=0,deadline=0,aborted=false;
function quies(S,a,b,d){if((++nodes&1023)===0&&performance.now()>deadline)aborted=true;if(aborted)return 0;const sp=evaluate(S);if(sp>=b)return b;if(sp>a)a=sp;if(d>5)return a;
  for(const m of order(legal(S,true))){const v=-quies(make(S,m),-b,-a,d+1);if(v>=b)return b;if(v>a)a=v}return a}
function negamax(S,depth,a,b,ply){if((++nodes&1023)===0&&performance.now()>deadline)aborted=true;if(aborted)return 0;
  if(depth<=0)return quies(S,a,b,0);const ms=legal(S);if(!ms.length)return inCheck(S)?-MATE+ply:0;if(S.half>=100)return 0;
  for(const m of order(ms)){const v=-negamax(make(S,m),depth-1,-b,-a,ply+1);if(aborted)return 0;if(v>=b)return b;if(v>a)a=v}return a}
// level: 1 easy, 2 normal, 3 hard
export function bestMove(S,level=2,timeMs=1800){const ms=order(legal(S));if(!ms.length)return null;nodes=0;aborted=false;deadline=performance.now()+(level===3?timeMs:level===2?1200:500);
  const maxD=level===1?1:level===2?2:5;let best=ms[0],scores=null;
  for(let d=1;d<=maxD;d++){const sc=[];let a=-MATE*2,bm=null;
    for(const m of ms){const v=-negamax(make(S,m),d-1,-MATE*2,level===1?MATE*2:-a,1);if(aborted)break;const noisy=v+(level===1?(Math.random()-.5)*160:0);sc.push([m,noisy]);if(noisy>a){a=noisy;bm=m}}
    if(aborted)break;best=bm||best;scores=sc;ms.sort((x,y)=>{const sx=sc.find(s=>s[0]===x),sy=sc.find(s=>s[0]===y);return(sy?sy[1]:-1e9)-(sx?sx[1]:-1e9)});if(a>MATE-1000)break}
  return best}
export function perft(S,d){if(d===0)return 1;let n=0;for(const m of legal(S))n+=perft(make(S,m),d-1);return n}
