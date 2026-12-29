#!/usr/bin/env python3
"""YouTube SEO Analyzer — by Abu Talha / Cyber Solution BD. Score a YouTube title, description and tags."""
def score(title,desc="",tags=""):
    s=0;tips=[]
    if 30<=len(title)<=60:s+=40
    else:tips.append("Title 30-60 characters rakho")
    if len(desc)>=150:s+=30
    else:tips.append("Description kompokkhe 150 characters dao")
    if len([t for t in tags.split(",") if t.strip()])>=5:s+=30
    else:tips.append("Kompokkhe 5 ta tag dao")
    return {"score":s,"tips":tips}
def main():
    import argparse,json;a=argparse.ArgumentParser();a.add_argument("--title",required=True);a.add_argument("--desc",default="");a.add_argument("--tags",default="");x=a.parse_args();print(json.dumps(score(x.title,x.desc,x.tags),indent=2,ensure_ascii=False))

if __name__=="__main__":main()
