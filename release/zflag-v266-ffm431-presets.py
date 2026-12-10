"""ZFLAG v2.0.66: FFM 4.3.1 preset interoperability in the MAIN desktop app.
Retains existing Tauri UI, native engine, updater, and installer.
No upstream process-memory, offset discovery, stealth, or integrity-triggered
preset mutation routines are copied.
"""
from pathlib import Path
import json, sys
root=Path(sys.argv[1])
lib=root/"src/FlagLibrary.tsx"
s=lib.read_text(encoding="utf-8")
def once(a,b):
 global s
 if s.count(a)!=1: raise RuntimeError(f"Unexpected importer anchor: {a[:100]}")
 s=s.replace(a,b,1)
once('  const [ffmError,setFfmError]=useState(false)', '''  const [ffmError,setFfmError]=useState(false)
  const [ffmChoices,setFfmChoices]=useState<unknown[]>([])
  const [ffmIndex,setFfmIndex]=useState(0)
  function ffmChoiceName(item:unknown,index:number):string {
    if (item && typeof item==="object" && "name" in item &&
        typeof item.name==="string" && item.name.trim()) return item.name.trim().slice(0,120)
    return "Preset "+(index+1)
  }''')
once('    setFfmMessage(""); setFfmError(false)\n    try {','    setFfmMessage(""); setFfmError(false); setFfmChoices([]); setFfmIndex(0)\n    try {')
once('      const flags:Record<string,string|number|boolean>={}', '''      if (sources.length>1) {
        setFfmChoices(sources)
        setFfmMessage("Choose one preset to import. No editor changes yet.")
        return
      }
      mergeFfmSelection(sources)
    } catch (err) {
      setFfmError(true)
      setFfmMessage(err instanceof Error ? err.message : "Invalid preset")
    }
  }
  function mergeFfmSelection(sources:unknown[]) {
    setFfmMessage(""); setFfmError(false)
    const object=(value:unknown):value is Record<string,unknown> =>
        value !== null && typeof value === "object" && !Array.isArray(value)
    try {
      const flags:Record<string,string|number|boolean>={}''')
once('      onMerge(flags)\n      setFfmMessage(', '      onMerge(flags)\n      setFfmChoices([])\n      setFfmMessage(')
once('      {ffmMessage && <p role="status"', '''      {ffmChoices.length>0 && <div className="zfl-ffm-picker">
        <label>Preset to import
          <select aria-label="Choose FFM preset" value={ffmIndex}
                  onChange={event=>setFfmIndex(Number(event.currentTarget.value))}>
            {ffmChoices.map((item,index)=><option key={index} value={index}>{ffmChoiceName(item,index)}</option>)}
          </select>
        </label>
        <button type="button" onClick={()=>mergeFfmSelection([ffmChoices[ffmIndex]])}>Add selected preset</button>
        <button type="button" onClick={()=>{setFfmChoices([]);setFfmMessage("Import cancelled. No changes made.")}}>Cancel</button>
      </div>}
      {ffmMessage && <p role="status"''')
once('Adds a typed draft to your editor. Version-specific offsets and live-memory methods are excluded.','Choose individual FFM 4.3.1 presets and add typed drafts to your editor. Version-specific offsets and live-memory methods are excluded.')
lib.write_text(s,encoding="utf-8")
css=root/"src/FlagLibraryEnhanced.css"
css.write_text(css.read_text(encoding="utf-8")+"\n.zfl-ffm-picker{display:flex;flex-basis:100%;flex-wrap:wrap;align-items:center;gap:10px}.zfl-ffm-picker select,.zfl-ffm-picker button{max-width:100%;padding:7px 10px;background:#171717;color:#eee;border:1px solid #555;border-radius:6px}.zfl-ffm-picker button{cursor:pointer}\n",encoding="utf-8")
for rel in ("package.json","src-tauri/tauri.conf.json"):
 p=root/rel
 data=json.loads(p.read_text(encoding="utf-8"))
 assert data["version"]=="2.0.65"
 data["version"]="2.0.66"
 p.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
p=root/"src-tauri/Cargo.toml"
t=p.read_text(encoding="utf-8")
assert 'version = "2.0.65"' in t
p.write_text(t.replace('version = "2.0.65"','version = "2.0.66"',1),encoding="utf-8")
for rel in ("src/App.tsx",):
 p=root/rel
 p.write_text(p.read_text(encoding="utf-8").replace("2.0.65","2.0.66"),encoding="utf-8")
for folder in ("tests","scripts"):
 for p in (root/folder).rglob("*"):
  if p.suffix.lower() not in (".py",".ps1",".ts",".tsx",".js",".json"):continue
  try:t=p.read_text(encoding="utf-8")
  except UnicodeError:continue
  if "2.0.65" in t:p.write_text(t.replace("2.0.65","2.0.66"),encoding="utf-8")
(root/"tests/test_v266_ffm_collection.py").write_text('''import unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class FFMCollectionTests(unittest.TestCase):
 def test_explicit_selection(self):
  s=(ROOT/"src/FlagLibrary.tsx").read_text(encoding="utf-8")
  self.assertIn("setFfmChoices(sources)",s)
  self.assertIn("No editor changes yet.",s)
  self.assertIn("mergeFfmSelection([ffmChoices[ffmIndex]])",s)
  self.assertIn("Import cancelled. No changes made.",s)
  self.assertIn("Nothing injected.",s)
 def test_limits_and_validation_preserved(self):
  s=(ROOT/"src/FlagLibrary.tsx").read_text(encoding="utf-8")
  for marker in ("4*1024*1024","sources.length > 250","unique>20000","Number.isSafeInteger(value)"):
   self.assertIn(marker,s)
 def test_version(self):
  for f in ("package.json","src-tauri/tauri.conf.json"):
   self.assertEqual(json.loads((ROOT/f).read_text(encoding="utf-8"))["version"],"2.0.66")
''',encoding="utf-8")
print("Main ZFLAG desktop 2.0.66: individual FFM preset choice, original UI and engine retained.")
