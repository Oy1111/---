python3 -c "
import json
a=json.load(open('scan_22.json'));b=json.load(open('scan_51.json'))
json.dump(a+b,open('scan.json','w'),ensure_ascii=False)
print(len(a),len(b))"
python3 align.py 0.6 > align_out.txt
