import React from "react";
import {registerRoot, Composition, useCurrentFrame, interpolate, Easing} from "remotion";
const INK="#0B0A0A", TEXT="#FFFFFF", MUTED="#9B8C87", LACQUER="#D81E28";
const Stat = () => {
  const f = useCurrentFrame();
  const n = Math.round(interpolate(f, [0, 36], [0, 127], {extrapolateRight:"clamp", easing:Easing.out(Easing.cubic)}));
  return (
    <div style={{width:1920,height:1080,background:INK,display:"flex",flexDirection:"column",
      alignItems:"center",justifyContent:"center",fontFamily:"Inter, sans-serif"}}>
      <div style={{display:"flex",alignItems:"flex-start"}}>
        <span style={{fontSize:240,fontWeight:900,color:LACQUER,fontVariantNumeric:"tabular-nums"}}>{n}</span>
        <span style={{fontSize:110,fontWeight:700,color:TEXT,marginLeft:16,marginTop:20}}>$</span>
      </div>
      <div style={{fontSize:56,fontWeight:600,color:MUTED,letterSpacing:10,marginTop:24}}>PER CARAT</div>
    </div>);
};
registerRoot(() => <Composition id="Stat" component={Stat} durationInFrames={900} fps={30} width={1920} height={1080}/>);
