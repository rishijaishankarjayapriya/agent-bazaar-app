// Agent Bazaar static audit — zero deps. Run: node tests/audit.mjs
import {readFileSync,existsSync,readdirSync} from 'node:fs';
import {dirname,join} from 'node:path';import {fileURLToPath} from 'node:url';
const root=join(dirname(fileURLToPath(import.meta.url)),'..');
let pass=0,fail=0;const lines=[];
const check=(name,ok,note='')=>{ok?pass++:fail++;lines.push(`${ok?'PASS':'FAIL'}  ${name}${note?' — '+note:''}`)};
const read=p=>readFileSync(join(root,p),'utf8');
// www files
for(const f of ['index.html','app.js','core.js','styles.css','manifest.webmanifest','icon.svg','privacy.html','icon-192.png','icon-512.png','icon-maskable-512.png'])
  check(`www/${f} exists`,existsSync(join(root,'www',f)));
const html=read('www/index.html');
check('title Agent Bazaar',/Agent Bazaar/.test(html));
check('privacy link in app',/privacy\.html/.test(html));
check('SW unregister guard',/getRegistrations/.test(html));
check('no sw.js packaged',!existsSync(join(root,'www/sw.js')));
// JS syntax
for(const f of ['www/app.js','www/core.js']){
  try{new Function(read(f));check(`${f} syntax`,true)}catch(e){check(`${f} syntax`,false,e.message)}
}
// privacy truthful markers
const priv=read('www/privacy.html');
for(const m of ['rishuapp.official@gmail.com','UTR','local storage','no ads','does not sell'])
  check(`privacy mentions ${m}`,priv.toLowerCase().includes(m.toLowerCase()));
// manifest
const man=JSON.parse(read('www/manifest.webmanifest'));
check('manifest name',/Agent Bazaar/.test(man.name||''));
for(const ic of man.icons||[])check(`manifest icon ${ic.src}`,existsSync(join(root,'www',ic.src)));
// package identity everywhere
const pkg='com.rishijaishankarjayapriya.agentbazaar';
check('capacitor appId/appName',read('capacitor.config.json').includes(pkg)&&read('capacitor.config.json').includes('"Agent Bazaar"'));
check('gradle applicationId',read('android/app/build.gradle').includes(pkg));
check('strings app name + package',read('android/app/src/main/res/values/strings.xml').includes('>Agent Bazaar<')&&read('android/app/src/main/res/values/strings.xml').includes(pkg));
check('MainActivity package',read('android/app/src/main/java/com/rishijaishankarjayapriya/agentbazaar/MainActivity.java').includes(`package ${pkg};`));
const vars=read('android/variables.gradle');
check('SDK 36 / min 24',/targetSdkVersion = 36/.test(vars)&&/minSdkVersion = 24/.test(vars));
const man2=read('android/app/src/main/AndroidManifest.xml');
check('INTERNET permission',man2.includes('android.permission.INTERNET'));
check('no camera/location/contacts/sms',!/CAMERA|ACCESS_.*_LOCATION|READ_CONTACTS|SEND_SMS/.test(man2));
check('allowBackup false',/allowBackup="false"/.test(man2));
check('cleartext off',/usesCleartextTraffic="false"/.test(man2));
// workflow: one secret, alias, artifact
const wf=read('.github/workflows/android-release.yml');
check('workflow name',wf.includes('Android release AAB (Agent Bazaar)'));
check('alias agentbazaar-upload',wf.includes('agentbazaar-upload'));
check('artifact agentbazaar-release-aab',wf.includes('agentbazaar-release-aab'));
const secrets=[...new Set([...wf.matchAll(/secrets\.([A-Z_]+)/g)].map(m=>m[1]))];
check('only one secret referenced',secrets.length===1&&secrets[0]==='ANDROID_KEYSTORE_PASSWORD',secrets.join(','));
check('audit wired in workflow',wf.includes('node tests/audit.mjs'));
// no leftover / no secret material in repo text files
const skip=new Set(['node_modules','store-assets']);
let leftover=[],secretFiles=[];
const walk=d=>{for(const e of readdirSync(join(root,d),{withFileTypes:true})){
  const rel=d?`${d}/${e.name}`:e.name;
  if(skip.has(e.name))continue;
  if(e.isDirectory())walk(rel);
  else{
    if(/\.(keystore|jks|aab|apk)$/.test(e.name)&&!e.name.endsWith('.enc'))secretFiles.push(rel);
    if(/\.(html|js|mjs|json|xml|gradle|yml|md|py|css|svg|webmanifest)$/.test(e.name)){
      const t=read(rel);
      const scrubbed=t.replace(/<script>\/\*virelion-english4\*\/[\s\S]*?<\/script>/,'').replace(/KadaiMate AI by Virelion Technologies/g,'');
      if(new RegExp('kadai'+'mate','i').test(scrubbed))leftover.push(rel);
      if(/BEGIN (RSA )?PRIVATE KEY/.test(t))secretFiles.push(rel);
    }
  }}};
walk('');
check('no leftover previous-app references',leftover.length===0,leftover.join(','));
check('no keystore/private-key files',secretFiles.length===0,secretFiles.join(','));
// store assets: PNG sizes + b64 twins (workflow materializes from b64 if PNG absent)
const pngSize=p=>{const b=readFileSync(join(root,p));return[b.readUInt32BE(16),b.readUInt32BE(20)]};
const eq=(p,w,h)=>{if(!existsSync(join(root,p)))return false;const[a,b]=pngSize(p);return a===w&&b===h};
const asset=(name,w,h)=>{
  const png=`store-assets/${name}`,b64=`android/assets-src/${name}.b64`;
  if(existsSync(join(root,png)))check(`${name} ${w}x${h}`,eq(png,w,h));
  else check(`${name} b64 present (PNG materialized in CI)`,existsSync(join(root,b64)));
  check(`${name}.b64 exists`,existsSync(join(root,b64)));
};
asset('icon-512.png',512,512);
asset('icon-maskable-512.png',512,512);
asset('feature-graphic-1024x500.png',1024,500);
for(let i=1;i<=4;i++)asset(`screenshot-${i}-1080x1920.png`,1080,1920);
console.log(lines.join('\n'));console.log(`\n${pass} pass, ${fail} fail`);
process.exit(fail?1:0);
