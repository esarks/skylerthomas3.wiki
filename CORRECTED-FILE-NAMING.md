# Corrected File Naming
## ORIGINAL vs REVISED - Fixed!

**Date:** October 16, 2025 - 12:15 PM
**Issue:** Files from skylerthomas2wiki were incorrectly labeled as REVISED
**Resolution:** ✓ COMPLETE - Proper ORIGINAL vs REVISED naming applied

---

## The Issue

When files were initially transferred from skylerthomas2wiki, they were incorrectly renamed with the REVISED- prefix. However, these files are the ORIGINAL source content, not revised versions.

The actual REVISED versions are the files that were already in skylerthomas3.wiki, created during the publisher editing process.

---

## The Fix

All transferred files have been renamed from REVISED- to ORIGINAL- to accurately reflect their status.

---

## Correct File Organization

### ORIGINAL Files (from skylerthomas2wiki)

These are the source files from the original book, brought over for reference and comparison.

#### Pre-Book Content (6 files)
```
ORIGINAL-00_title-page.md
ORIGINAL-00_copyright-page.md
ORIGINAL-00_dedication.md
ORIGINAL-00_table-of-contents.md
ORIGINAL-00_book-structure.md
ORIGINAL-00_introduction-secular.md
```

#### Movement Introductions (3 files)
```
ORIGINAL-01_movement-1-swamp-intro-secular.md
ORIGINAL-06_movement-2-waters-edge-intro-secular.md
ORIGINAL-11_movement-3-unforced-rhythms-intro-secular.md
```

#### Post-Book Content (4 files)
```
ORIGINAL-99_epilogue.md
ORIGINAL-99_acknowledgments.md
ORIGINAL-99_about-author.md
ORIGINAL-99_how-to-access-songs.md
```

**Total ORIGINAL files:** 13

---

### REVISED Files (publisher review versions)

These are the actual revised versions created during the publisher editing workflow.

#### Introduction
```
REVISED-00_introduction-PUBLISHER.md  (✓ This is the revised version)
```

#### Movement Introductions
```
REVISED-01_movement-1-intro.md
REVISED-06_movement-2-intro.md
REVISED-11_movement-3-intro.md
```

#### Chapters
```
REVISED-02_chapter-01-my-swamp.md
REVISED-02_chapter-01-my-swamp-WITH-BOTH-SONGS.md
REVISED-03_chapter-02-but-then-i-prayed.md
REVISED-04_chapter-03-dying-changes.md
REVISED-07_chapter-04-living-waters-edge.md
REVISED-08_chapter-05-shadow-grace.md
REVISED-09_chapter-06-amazing-grace.md
REVISED-10_chapter-07-dig-deeper.md
REVISED-12_chapter-08-unforced-rhythms.md
```

**Total REVISED files:** 13+

---

## Key Corrections Made

### Introduction Files
- **BEFORE:**
  - `REVISED-00_introduction-secular.md` (WRONG - this was the original)
  - `00_introduction-PUBLISHER.md` (not labeled as REVISED)

- **AFTER:**
  - `ORIGINAL-00_introduction-secular.md` ✓ Correct
  - `REVISED-00_introduction-PUBLISHER.md` ✓ Correct

### Movement Introductions
- **BEFORE:**
  - `REVISED-01_movement-1-swamp-intro-secular.md` (WRONG)
  - `REVISED-06_movement-2-waters-edge-intro-secular.md` (WRONG)
  - `REVISED-11_movement-3-unforced-rhythms-intro-secular.md` (WRONG)

- **AFTER:**
  - `ORIGINAL-01_movement-1-swamp-intro-secular.md` ✓
  - `ORIGINAL-06_movement-2-waters-edge-intro-secular.md` ✓
  - `ORIGINAL-11_movement-3-unforced-rhythms-intro-secular.md` ✓

### Pre-Book Content
- **BEFORE:** All labeled REVISED-00_* (WRONG)
- **AFTER:** All labeled ORIGINAL-00_* ✓

### Post-Book Content
- **BEFORE:** All labeled REVISED-99_* (WRONG)
- **AFTER:** All labeled ORIGINAL-99_* ✓

---

## Naming Logic

### ORIGINAL-
Files with this prefix are:
- **Source:** Transferred from skylerthomas2wiki
- **Purpose:** Reference material for comparison
- **Status:** Original book content
- **Use:** Compare against revised versions
- **Timestamp:** Oct 16 10:35 (when copied)

### REVISED-
Files with this prefix are:
- **Source:** Created/edited in skylerthomas3.wiki
- **Purpose:** Publisher review edition
- **Status:** Edited for publication
- **Use:** Manuscript assembly
- **Timestamp:** Various (Oct 16 07:58, 08:23, 09:52, etc.)

---

## How to Identify Which is Which

### Quick Check: Timestamps
```bash
ls -lah | grep "Oct 16 10:35"  # ORIGINAL files (copied at this time)
ls -lah | grep -v "Oct 16 10:35" | grep "REVISED"  # Actual REVISED files
```

### Quick Check: File Attributes
ORIGINAL files have `@` attribute (extended attributes from copy):
```
-rw-r--r--@  1 paulmarshall  staff   18K Oct 16 10:35 ORIGINAL-00_introduction-secular.md
             ^ this @ indicates copied file
```

REVISED files don't have `@`:
```
-rw-r--r--   1 paulmarshall  staff   11K Oct 16 08:23 REVISED-00_introduction-PUBLISHER.md
             ^ no @ - created in skylerthomas3.wiki
```

### Quick Check: File Size
For introductions:
- ORIGINAL: 18K (longer, original version)
- REVISED: 11K (shorter, edited for publisher)

---

## Why This Matters

### 1. Clarity
- **ORIGINAL** = Source material from skylerthomas2
- **REVISED** = Edited for publisher review
- No confusion about which version to use

### 2. Comparison
Can now easily compare:
- ORIGINAL vs REVISED introductions
- ORIGINAL vs REVISED movement intros
- See what was edited/cut/changed

### 3. Workflow
Workflow 3 tracks REVISED files for publisher submission. ORIGINAL files are reference only.

### 4. Assembly
When assembling final manuscript:
- Use REVISED- files (these are edited)
- Reference ORIGINAL- files if needed
- Don't accidentally use wrong version

---

## File Count Summary

| Type | Count | Purpose |
|------|-------|---------|
| ORIGINAL files | 13 | Reference from skylerthomas2wiki |
| REVISED files | 13+ | Publisher review edition |
| **Total** | **26+** | Complete set for comparison |

---

## For Publisher Manuscript Assembly

**Use these files:**

### Pre-Book
- `REVISED-00_introduction-PUBLISHER.md` ✓ (NOT the ORIGINAL-00_introduction-secular.md)
- ORIGINAL-00_* files (title, copyright, dedication, TOC) - these haven't been revised yet

### Movement Intros
- `REVISED-##_movement-#-intro.md` ✓ (NOT the ORIGINAL-##_*-secular.md files)

### Chapters
- All `REVISED-##_chapter-##-*.md` files ✓

### Post-Book
- ORIGINAL-99_* files - these haven't been revised yet

---

## Commands for Reference

### List only ORIGINAL files
```bash
ls -lah | grep "ORIGINAL"
```

### List only REVISED files
```bash
ls -lah | grep "REVISED"
```

### Count each type
```bash
ls -lah | grep "ORIGINAL" | wc -l  # Count ORIGINAL
ls -lah | grep "REVISED" | wc -l   # Count REVISED
```

### Compare introduction versions
```bash
wc -l ORIGINAL-00_introduction-secular.md REVISED-00_introduction-PUBLISHER.md
```

### Compare movement intro versions
```bash
diff ORIGINAL-01_movement-1-swamp-intro-secular.md REVISED-01_movement-1-intro.md
```

---

## Important Notes

### Multiple Versions Available

You now have TWO versions of:
- **Introduction:** ORIGINAL-00_introduction-secular.md (18K) vs REVISED-00_introduction-PUBLISHER.md (11K)
- **Movement 1 Intro:** ORIGINAL-01_movement-1-swamp-intro-secular.md vs REVISED-01_movement-1-intro.md
- **Movement 2 Intro:** ORIGINAL-06_movement-2-waters-edge-intro-secular.md vs REVISED-06_movement-2-intro.md
- **Movement 3 Intro:** ORIGINAL-11_movement-3-unforced-rhythms-intro-secular.md vs REVISED-11_movement-3-intro.md

This allows you to:
1. Compare what was changed
2. Restore content if needed
3. See editing progression
4. Choose which version to use

### For Publisher: Use REVISED

**When assembling the publisher manuscript, use:**
- ✓ REVISED-00_introduction-PUBLISHER.md
- ✓ REVISED-##_movement-#-intro.md files
- ✓ REVISED-##_chapter-##-*.md files
- ORIGINAL-00_* pre-book content (not yet revised)
- ORIGINAL-99_* post-book content (not yet revised)

---

## Next Steps

1. ✓ File naming corrected
2. Review REVISED vs ORIGINAL to see what was edited
3. Continue adding revised chapters (use REVISED- prefix)
4. When ready, revise pre-book content (title, copyright, etc.)
5. When ready, revise post-book content (epilogue, acknowledgments, etc.)
6. Assemble final manuscript from all REVISED- files

---

## Correction Summary

| What | Before | After | Status |
|------|--------|-------|--------|
| Introduction | REVISED-00_introduction-secular.md | ORIGINAL-00_introduction-secular.md | ✓ Fixed |
| Introduction | 00_introduction-PUBLISHER.md | REVISED-00_introduction-PUBLISHER.md | ✓ Fixed |
| Movement Intros | REVISED-##_*-secular.md | ORIGINAL-##_*-secular.md | ✓ Fixed |
| Pre-Book | REVISED-00_* | ORIGINAL-00_* | ✓ Fixed |
| Post-Book | REVISED-99_* | ORIGINAL-99_* | ✓ Fixed |

**All files now correctly labeled!**

---

**Correction Applied:** October 16, 2025 - 12:15 PM
**Files Corrected:** 13 files renamed from REVISED- to ORIGINAL-
**Files Corrected:** 1 file renamed to REVISED-00_introduction-PUBLISHER.md
**Status:** ✓ COMPLETE - Accurate naming achieved

---

**Thank you for catching this! The naming is now accurate and meaningful.**
