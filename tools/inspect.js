()=>{window.renderAudit=(h,k)=>{
 const wanted=[[1,1,0],[1,0,0],[0,0,0],[0,1,0],[1,0,1],[1,1,1]][h]
 const change=(id,v)=>{let b=document.getElementById(id);if((b.getAttribute('aria-pressed')==='true')!==!!v)b.click()}
 change('pin',wanted[0]);change('bloom',wanted[1]);change('hat',wanted[2]);change('coat',k&1);change('skirt',!(k&2));change('pot',k&4)
 if([+gear[0],+gear[1],+hat].join()!=wanted.join()||+wearing!=(k&1)||+skirt!=+!(k&2)||+holding!=+(k>=4))throw Error("state "+h+" "+k)
 if(!k){window.frontChest=[];window.necks=[];window.grid=document.createElement('canvas');grid.width=9*200;grid.height=8*324}
 let g=grid.getContext('2d'),flags=[]
 for(let n=0;n<9;n++){
  angle=n%8;topMix=+(n===8);draw()
  let dx=!skirt?(n===2?13:n===6?-13:0):0
  let mask=pen.getImageData(0,0,600,972).data
  let count=0;for(let j=0;j<mask.length;j+=4)if(mask[j+1]<172){count++;let x=(j/4)%600,y=(j/4/600)|0;if(x<2||x>597||y<2||y>969)throw Error("border "+h+" "+k+" "+n)}if(count<500)throw Error("empty")
  if(n===4&&!hat){
   // Follow the ink all the way to the hair, including the previously
   // untested shoulder notch above the first sleeve sample at y=255.
   const shoulder=pen.getImageData(220,229,165,44).data
   for(const side of [-1,1]){
    let last=0
    for(let radius=70;radius>=54;radius--){
     const x=82+side*radius
     let row=0
     while(row<44&&shoulder[(row*165+x)*4+1]>180)row++
     if(row>=44||last&&row>last+2)throw Error("Rear shoulder gap "+h+" "+k+" "+side+" "+radius)
     last=row
    }
   }
  }
  if(n===4&&!wearing&&!holding){
   const margin=pen.getImageData(42,585,56,165).data
   for(let j=0;j<margin.length;j+=4){
    if(margin[j]-margin[j+2]>25)throw Error("Detached rear sleeve "+h+" "+k)
   }
  }
  if(n===4&&holding&&!wearing){
   // Follow the exterior ink from each shoulder down to the cuff.
   for(const side of [-1,1]){
    let last=302+side*(hat?109:81)
    for(let y=hat?335:255;y<=466;y++){
     let edge=-1
     for(let x=302+side*137;Math.abs(x-302)>60;x-=side){
      if(mask[4*(y*600+x)+1]<175){edge=x;break}
     }
     if(edge<0||Math.abs(edge-last)>4)throw Error("Rear sleeve discontinuity "+h+" "+k+" "+side+" "+y)
     last=edge
    }
   }
  }
  if(n===7&&!wearing&&!skirt){
   const legs=pen.getImageData(210,523,180,419).data
   if(!holding)necks[40]=legs
   else if(legs.some((v,j)=>v!==necks[40][j]))throw Error("315-degree legs moved "+h)
  }
  if(n===0&&!wearing){
   const chest=pen.getImageData(240,251,112,92).data
   if(skirt)frontChest[k]=chest
   else if(chest.some((v,j)=>v!==frontChest[k-2][j]))throw Error("Front tunic changed "+h+" "+k)
  }
  if(n===0&&holding&&!wearing){
   // Check both cuff tips below the former horizontal clipping line.
   const cuffs=[206,377].map(x=>pen.getImageData(x,522,6,6).data)
   if(skirt)window.cuffTips=cuffs
   else cuffs.forEach((tip,i)=>{
    if(tip.some((v,j)=>v!==window.cuffTips[i][j]))throw Error("Front cuff clipped "+h+" "+i)
   })
  }
  if(n===8){
   const shoes=pen.getImageData(270,634,76,40).data
   if(k<4)necks[32+k]=shoes
   else if(shoes.some((v,j)=>v!==necks[28+k][j]))throw Error("Overhead shoes moved "+h+" "+k)
  }
  if(n<8){
   const index=(k%4)*8+n
   const data=pen.getImageData(242+dx,194,114,66).data
   if(k<4)necks[index]=data
   else {
    let diff=0
    for(let j=0;j<data.length;j+=4)if(Math.abs(data[j+1]-necks[index][j+1])>1)diff++
    if(diff)flags.push([n,diff])
   }
  }
  g.imageSmoothingQuality='high';g.drawImage(stage,200*n,k*324,200,324)
  if(n<8){angle=n+.5;draw()}
 }
 return flags}}
