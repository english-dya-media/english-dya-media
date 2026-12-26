source /home/claude/reel/.venv/bin/activate; cd /home/claude/v3
st() { SIDE=3d python render.py "$1" still "$2" "$3" "$4" "${@:5}" 2>&1 | grep -v "^Fra\|^Saved\|^$\|Time:\|^Blender\|^Read"; }
cs() { python comp.py "$1" still "$2" "$3" "${@:4}"; }                      # composite stills from preview frames
vo() { python voice.py "$@" 2>&1 | grep "^CHECK\|^VOICE\|Error"; }
both() { n=$1; o=$2; shift 2; rm -f $o; st $n /tmp/r_$n.jpg ${PCT:-60} 1 "$@" > /tmp/st_$n.log 2>&1; if grep -q "STILL ok" /tmp/st_$n.log; then cs $n $o ${SC:-.42} "$@" 2>&1 | grep -v "gvt1\|agent-proxy\|llowed\|README" | tail -n 4; echo ok $n; else grep -v "gvt1\|agent-proxy\|llowed\|README\|CUEW" /tmp/st_$n.log | tail -n 5 | cut -c1-600; fi; }
