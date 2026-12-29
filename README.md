# YouTube SEO Analyzer

Score a YouTube title, description and tags. By **Abu Talha** — Cyber Solution BD. https://talha441.github.io/abutalha/

## 📖 বিস্তারিত গাইডলাইন / Detailed Guideline

### কার জন্য? / Who is it for?
সাধারণ মানুষ, student, freelancer, ব্যবসায়ী — সবার জন্য সহজ করে বানানো।

### আগে যা install লাগবে / Prerequisites
- **Python 3.10+** — computer: https://www.python.org/downloads/ ; মোবাইলে Termux (F-Droid থেকে) তারপর:
```bash
pkg install python git -y
```
- আর কোনো package লাগবে না (standard library only)।

### Step 1 — Download
```bash
git clone https://github.com/talha441/youtube-seo-analyzer.git
```

### Step 2 — Folder-এ ঢোকো
```bash
cd youtube-seo-analyzer
```

### Step 3 — Run করো
```bash
python ytseo.py --title "How to Stay Safe Online in Bangladesh" --desc "Full guide..." --tags "safety,online,bangladesh,cyber,tips"
```

Windows-এ `python`, Mac/Linux/Termux-এ কাজ না করলে `python3` দাও।

### Step 4 — Test (সব ঠিক আছে কিনা)
```bash
python -m unittest discover -s tests -v
```
`OK` আসলে সব ঠিক।

### সমস্যা হলে / Troubleshooting
- `python not found` → Python install করো, Termux-এ `pkg install python -y`
- `git not found` → Termux-এ `pkg install git -y`, computer-এ https://git-scm.com
- তবু সমস্যা হলে GitHub repo-তে **Issues**-এ screenshot দিয়ে লেখো।

## ⚖️ License
Copyright © 2026 Abu Talha — Cyber Solution BD. **All Rights Reserved.** দেখা ও নিজের কাজে চালানো যাবে; copy/modify/distribute/sell করতে লিখিত অনুমতি লাগবে। Provided "AS IS" without warranty.
