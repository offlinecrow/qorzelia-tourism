const variants=[[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [["Private vehicle", 850, 7]], [["Shared", 280], ["Private party", 1495, 0]], [], [["Marina \u00b7 60 min", 119], ["Atlantis \u00b7 75 min", 135], ["Extended \u00b7 90 min", 149]], [], [], [], [], [["Private charter", 23500, 20]], [["Standard", 1200], ["Alternate seating \u00b7 confirm deck", 1400]], [["Lower deck", 1000], ["Upper deck", 1250]], [["Upper deck", 1100], ["Lower deck", 1500]], [["Lower deck", 1200], ["Middle deck", 1500], ["Upper deck", 1600]], [["Lower deck", 2500], ["Upper deck", 3600]], [["Lower deck", 1700], ["Upper deck", 2600], ["VIP", 4200]]];const rates=[195, 250, 350, 395, 165, 315, 695, 995, 135, 185, 179, 320, 95, 185, 425, 695, 850, 280, 450, 119, 125, 50, 350, 699, 23500, 1200, 1000, 1100, 1200, 2500, 1700];
const $=id=>document.getElementById(id)
$('menu').onclick=()=>$('menu').setAttribute('aria-expanded',$('nav').classList.toggle('open'))
let pos=0
function slide(d){
 pos=(pos+d+3)%3
 $('scene').style.background=pos?'url(tours.png) right '+(pos===1?'top':'bottom')+' / '+(innerWidth>$('scene').offsetHeight?'202% auto':'auto 202%'):''
 $('place').textContent=['Lahbab Desert, Dubai','Downtown Dubai','Grand Mosque, Abu Dhabi'][pos]
 $('num').textContent='0'+(pos+1)
 $('progress').style.width=(pos+1)*100/3+'%'
}
if($('scene'))window.onresize=()=>slide(0)
if($('search')){
 const list=document.querySelector('.grid'),cards=[...list.children]
 function filter(){
 const match=cards.filter(a=>(!$('city').value||a.dataset.city===$('city').value)&&(!$('category').value||a.dataset.cat===$('category').value)&&a.textContent.toLowerCase().includes($('search').value.trim().toLowerCase()))
 const order=[0,1,-1][$('sort').selectedIndex]
 list.replaceChildren(...match.sort((a,b)=>order*(a.dataset.price-b.dataset.price)))
 $('count').textContent=match.length?match.length+' results':'No matches. Try another category or clear the search.'
 }
 document.querySelector('.filters').oninput=filter
 filter()
}
const form=$('inquiry'),choice=$('choice')
if(choice){
 const i=new URLSearchParams(location.search).get('tour')
 if(i!==null&&rates[i])choice.selectedIndex=Number(i)+1
 const now=new Date()
 form.elements.date.min=new Date(now-now.getTimezoneOffset()*60000).toISOString().slice(0,10)
 const tier=$('tier'),guests=form.elements.guests
 let last=-1
 form.oninput=()=>{
 const index=choice.selectedIndex-1
 const options=variants[index]||[]
 if(last!==index){
 last=index
 tier.replaceChildren(...options.map(([label,price])=>new Option(label+' · AED '+price,label)))
 tier.disabled=$('tierLabel').hidden=!options.length
 }
 const [,rate,limit]=options[tier.selectedIndex]||['',rates[index]]
 guests.max=limit||100
 const group=limit!==undefined
 $('estimate').textContent=!rate?'Price on request':!guests.validity.valid?'Choose between 1 and '+guests.max+' guests.':'Sample total AED '+rate*(group?1:Number(guests.value))+(group?' per group'+(limit?' · up to '+limit+' guests':' · confirm capacity'):'')
 }
 form.oninput()
}
if(form){
 const local=location.hostname==='127.0.0.1'&&location.port==='8765'
 if(local)$('send').textContent='Save to local inbox ↗'
 form.onsubmit=async event=>{
 event.preventDefault()
 const data=Object.fromEntries(new FormData(form))
 if(choice)data.estimate=$('estimate').textContent
 $('send').disabled=true
 try{
 if(local){
 const res=await fetch('/inquiry',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
 if(!res.ok)throw Error()
 form.hidden=true
 $('status').textContent='Saved to the local inbox. No email sent or booking confirmed.'
 }else{
 const a=document.createElement('a')
 a.href='data:text/plain;charset=utf-8,'+encodeURIComponent(Object.entries(data).map(([k,v])=>k+': '+v).join('\n'))
 a.download='Marhaba-inquiry.txt'
 a.click()
 $('status').textContent='Download prepared. No inquiry sent or booking confirmed.'
 }
 }catch{$('status').textContent='Could not save. Check the local server and try again.'}
 finally{$('send').disabled=false}
 }
}
