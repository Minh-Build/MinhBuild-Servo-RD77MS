"""Generate GX Works3 XML (bodyMLD instruction list) from program text files.

Program text format (one instruction per line):
  ; text      -> statement (rung comment), written as ;*text
  # text      -> ignored (generator-only comment)
  anything else -> instruction, e.g. LD X0 / MOV K1 U0\\G4300
"""
import sys, datetime
from xml.sax.saxutils import quoteattr

NOW = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S+07:00")

def body(lines):
    out = []
    step = 0
    for raw in lines:
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith(";"):
            s = ";*" + s[1:].strip()
        out.append(f'                <instruction step="{step}" content={quoteattr(s)} />')
        step += 1
    out.append(f'                <instruction step="{step}" content="END" />')
    return "\n".join(out)

def pou(name, lines):
    return f'''      <pou name="{name}" pouType="program">
        <interface>
          <addData>
            <data name="http://www.mitsubishielectric.com/xml/interfaceVarsProperties" handleUnknown="implementation">
              <interfaceVarsProperties modificationDateTime="{NOW}" />
            </data>
          </addData>
        </interface>
        <body>
          <LD />
          <addData>
            <data name="http://www.mitsubishielectric.com/xml/bodyProperties" handleUnknown="implementation">
              <bodyProperties modificationDateTime="{NOW}" />
            </data>
            <data name="http://www.mitsubishielectric.com/xml/bodyMLD" handleUnknown="implementation">
              <bodyMLD>
{body(lines)}
              </bodyMLD>
            </data>
          </addData>
        </body>
        <addData>
          <data name="http://www.mitsubishielectric.com/xml/pouProperties" handleUnknown="implementation">
            <pouProperties modificationDateTime="{NOW}" />
          </data>
        </addData>
      </pou>'''

def inst(name, order):
    return f'''          <pouInstance name="{name}" typeName="">
            <addData>
              <data name="http://www.mitsubishielectric.com/xml/pouInstancePosition" handleUnknown="implementation">
                <pouInstancePosition order="{order}" />
              </data>
              <data name="http://www.mitsubishielectric.com/xml/pouInstanceExecuteOrder" handleUnknown="implementation">
                <pouInstanceExecuteOrder order="{order + 1}" />
              </data>
            </addData>
          </pouInstance>'''

def project(progs, project_name="Servo2Axis_RD77MS"):
    pous = "\n".join(pou(n, l) for n, l in progs)
    insts = "\n".join(inst(n, i) for i, (n, _) in enumerate(progs))
    return f'''<?xml version="1.0" encoding="utf-16"?>
<project xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns="http://www.plcopen.org/xml/tc6_0201">
  <fileHeader companyName="MITSUBISHI ELECTRIC CORPORATION" companyURL="http://www.mitsubishielectric.com" productName="GX Works3" productVersion="1.120A" creationDateTime="{NOW}" />
  <contentHeader name="{project_name}" modificationDateTime="{NOW}">
    <coordinateInfo>
      <fbd>
        <scaling x="1" y="1" />
      </fbd>
      <ld>
        <scaling x="1" y="1" />
      </ld>
      <sfc>
        <scaling x="1" y="1" />
      </sfc>
    </coordinateInfo>
  </contentHeader>
  <types>
    <dataTypes />
    <pous>
{pous}
    </pous>
  </types>
  <instances>
    <configurations>
      <configuration name="">
        <resource name="MAIN">
{insts}
          <addData>
            <data name="http://www.mitsubishielectric.com/xml/resourceExecutionType" handleUnknown="implementation">
              <resourceExecutionType type="scan" />
            </data>
            <data name="http://www.mitsubishielectric.com/xml/resourceProperties" handleUnknown="implementation">
              <resourceProperties modificationDateTime="{NOW}" />
            </data>
          </addData>
        </resource>
        <globalVars name="Global">
          <addData>
            <data name="http://www.mitsubishielectric.com/xml/varListProperties" handleUnknown="implementation">
              <varListProperties modificationDateTime="{NOW}" />
            </data>
          </addData>
        </globalVars>
      </configuration>
    </configurations>
  </instances>
  <addData>
    <data name="http://www.mitsubishielectric.com/xml/projectPlcType" handleUnknown="implementation">
      <projectPlcType name="R02" />
    </data>
  </addData>
</project>
'''

if __name__ == "__main__":
    # usage: genxml.py out.xml name1=file1.txt name2=file2.txt ...
    out = sys.argv[1]
    progs = []
    for arg in sys.argv[2:]:
        n, f = arg.split("=", 1)
        progs.append((n, open(f, encoding="utf-8").read().splitlines()))
    xml = project(progs)
    with open(out, "w", encoding="utf-16") as fh:
        fh.write(xml)
    print("wrote", out, sum(len(l) for _, l in progs), "lines")
