"""Inspect exported workflow plists and build a minimal transport template.
Signed Apple containers are intentionally not modified. No upload or Apple credentials.
"""
import argparse
import copy
import json
import plistlib
from pathlib import Path

def load(path):
    raw=Path(path).read_bytes()
    if raw.startswith(b"AEA1"):
        raise ValueError("Signed AEA1 container: an unsigned workflow plist is required for editing.")
    data=plistlib.loads(raw)
    if not isinstance(data,dict) or not isinstance(data.get("WFWorkflowActions"),list):
        raise ValueError("Not a workflow plist")
    return data

def inspect(data):
    return [{"index":i,"action":a.get("WFWorkflowActionIdentifier","unknown"),
             "parameter_keys":sorted(a.get("WFWorkflowActionParameters",{}))}
            for i,a in enumerate(data["WFWorkflowActions"])]

def build(template, indices):
    """Preserve native action parameters and references; refuse incomplete selection.
    This is a staging tool, not a finished dialogue shortcut generator.
    """
    actions=template["WFWorkflowActions"]
    if not indices or indices!=sorted(set(indices)) or min(indices)<0 or max(indices)>=len(actions):
        raise ValueError("Invalid action selection")
    result=copy.deepcopy(template)
    result["WFWorkflowActions"]=[copy.deepcopy(actions[i]) for i in indices]
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("template",type=Path)
    parser.add_argument("--inspect",action="store_true")
    parser.add_argument("--select",type=int,nargs="+")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    try:
        data=load(args.template)
        if args.inspect:
            print(json.dumps(inspect(data),indent=2))
        elif args.select is not None and args.output:
            args.output.write_bytes(plistlib.dumps(build(data,args.select),fmt=plistlib.FMT_BINARY))
        else:
            parser.error("Use --inspect or --select ... --output ...")
    except (ValueError,plistlib.InvalidFileException) as exc:
        parser.exit(2,str(exc)+"\n")

if __name__=="__main__":
    main()
