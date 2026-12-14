// Konsolen-Skript Einsetz-Chat 08.12.2026: Testläufe eines Tages in den SharePoint-Papierkorb (Vorlage für Paket 37)
(async()=>{
  const TAG = "";   // leer = heute; sonst z. B. "2026-12-07"
  const site="https://technoformgroup.sharepoint.com/sites/IMSKonzept";
  const H={Accept:"application/json;odata=nometadata"};
  const L=n=>site+"/_api/web/lists/getbytitle('"+n+"')/items";
  const g=async u=>(await (await fetch(u,{headers:H})).json()).value;
  const d0=new Date(); const pad=n=>String(n).padStart(2,"0");
  const tag=TAG||(d0.getFullYear()+"-"+pad(d0.getMonth()+1)+"-"+pad(d0.getDate()));
  const dur=await g(L("RG_Durchfuehrungen")+"?$select=Id,Title,RundgangName,Status,TestDatensatz,PrueferName&$filter=TagText eq '"+tag+"'&$top=100");
  if(!dur.length){console.log("Für "+tag+" gibt es keinen Lauf. Nichts zu tun.");return}
  if(dur.some(x=>x.TestDatensatz!==true)){console.log("ABBRUCH: Nicht-Testlauf dabei: "+dur.filter(x=>x.TestDatensatz!==true).map(x=>x.Id+" "+x.RundgangName).join(", "));return}
  const ids=dur.map(x=>x.Id);
  const erg=await g(L("RG_KategorieErgebnisse")+"?$select=Id,TestDatensatz&$filter=TagText eq '"+tag+"'&$top=500");
  const us=(await g(L("RG_Unterschriften")+"?$select=Id,DurchfuehrungID&$top=5000")).filter(x=>ids.includes(x.DurchfuehrungID));
  const mg=(await g(L("RG_Maengel")+"?$select=Id,DurchfuehrungID&$top=5000")).filter(x=>ids.includes(x.DurchfuehrungID));
  const tg=(await g(L("RG_Tage")+"?$select=Id,Title,TagText,TestDatensatz&$top=500")).filter(x=>x.TagText===tag);
  if(erg.some(x=>x.TestDatensatz!==true)||tg.some(x=>x.TestDatensatz!==true)){console.log("ABBRUCH: Nicht-Testdaten bei Kategorien oder Tagesabschluss.");return}
  const liste="Tag "+tag+":\n"+dur.map(x=>"- Lauf "+x.Id+" "+x.RundgangName+" ("+x.Status+", "+(x.PrueferName||"")+")").join("\n")+
    "\n\nDazu: "+erg.length+" Kategorien, "+mg.length+" Mängel, "+us.length+" Unterschriften, "+tg.length+" Tagesabschluss.\n\nAlles in den Papierkorb legen?";
  if(!confirm(liste)){console.log("Abgebrochen, nichts geändert.");return}
  const dig=(await (await fetch(site+"/_api/contextinfo",{method:"POST",headers:H})).json()).FormDigestValue;
  const rec=async(l,id)=>(await fetch(L(l)+"("+id+")/recycle",{method:"POST",headers:{...H,"X-RequestDigest":dig}})).status;
  let fehler=0; const weg=async(l,arr)=>{for(const x of arr){const s=await rec(l,x.Id); if(s!==200){fehler++;console.log("FEHLER "+s+" bei "+l+" "+x.Id)}}};
  await weg("RG_Unterschriften",us); await weg("RG_Maengel",mg); await weg("RG_Tage",tg);
  await weg("RG_KategorieErgebnisse",erg); await weg("RG_Durchfuehrungen",dur);
  const rest=(await g(L("RG_Durchfuehrungen")+"?$select=Id&$filter=TagText eq '"+tag+"'")).length;
  console.log((fehler?"Mit "+fehler+" Fehler(n). ":"Fertig. ")+dur.length+" Läufe, "+erg.length+" Kategorien, "+mg.length+" Mängel, "+us.length+" Unterschriften, "+tg.length+" Tagesabschluss im Papierkorb. Läufe für "+tag+" übrig: "+rest);
})()
