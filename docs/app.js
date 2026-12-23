'use strict';
const $ = id => document.getElementById(id);
const pct = n => (n*100).toFixed(1)+'%';
const meter = fraction => '<div class="meter"><i style="width:'+pct(Math.max(0,Math.min(1,fraction)))+'"></i></div>';
const pills = items => '<div class="chips">'+items.map(x=>'<span class="pill">'+x+'</span>').join('')+'</div>';
function presets(items, field, run) {
  items.forEach(([name,value]) => {
    const button = document.createElement('button');
    button.textContent = name;
    button.onclick = () => { $(field).value = value; run(); };
    $('presets').append(button);
  });
}

function score(x){
  const y=x.reduce((total,n,i)=>total+data.w[i]*n,data.bias);
  return Math.max(0,Math.min(y,100));
}
function render(){
  const x=data.w.map((_,i)=>Number($('x'+i).value));
  x.forEach((n,i)=>$('v'+i).textContent=n);
  const y=score(x),change=y-x[2];
  $('result').textContent=y.toFixed(2);
  $('bar').innerHTML=meter(y/100);
  $('diff').textContent=(change>=0?'+':'')+change.toFixed(2)+' points compared with the previous score.';
}
data.w.forEach((_,i)=>$('x'+i).oninput=render);
$('reset').onclick=()=>{[8,85,67].forEach((n,i)=>$('x'+i).value=n);render()};
$('metrics').innerHTML=[['Ridge model',data.metrics.mae],['Mean baseline',data.metrics.baseline_mae]].map(([label,value])=>
  '<div class="row"><span>'+label+'</span><b>'+value.toFixed(2)+' points</b></div>'+meter(value/data.metrics.baseline_mae)).join('');
render();
