# 📝 Planning Templates

> **Navigation:** [[INDEX]] • [[QUICK_RESUME]] • [[WORKFLOW]]
> **Tags:** #templates #planning #reference
> **Last Updated:** 2025-12-11
> **Purpose:** Reusable templates for consistent documentation

---

## 🎯 Quick Reference

Use these templates to maintain consistency when updating planning files. Copy and customize as needed.

---

## 📄 File Header Template

Use this header for all new planning files:

```markdown
# 📋 [File Title]

> **Navigation:** [[INDEX]] • [[QUICK_RESUME]] • [[current-status]]
> **Tags:** #tag1 #tag2 #tag3
> **Last Updated:** YYYY-MM-DD
> **Purpose:** Brief description of file purpose

---
```

---

## 📓 Session Log Entry Template

Add to the **TOP** of [session-log.md](session-log.md):

```markdown
## Session [N] - [Date]

### Metadata
- **Date:** YYYY-MM-DD HH:MM UTC
- **Developer:** [Name]
- **Duration:** [X] hours
- **Phase:** [[phase-X|Phase X - Name]]
- **Sprint:** Week X - [Focus Area]

### 🎯 Session Goals
- [ ] Goal 1
- [ ] Goal 2
- [ ] Goal 3

### ✅ Achievements
1. **[Achievement Title]**
   - Description of what was done
   - Impact on project
   - Files modified: [[file1]], [[file2]]

2. **[Achievement Title]**
   - Description
   - Impact

### 🔧 Technical Work
- **Files Created:**
  - `path/to/file.py` - Description
  - `path/to/file2.py` - Description

- **Files Modified:**
  - [[file-name]] - What changed
  - [[file-name2]] - What changed

- **Commands Run:**
  ```bash
  command here
  ```

### 📊 Progress Impact
- **Before:** X% complete
- **After:** Y% complete
- **Milestones:** M2.X → Status

### 🚧 Blockers & Issues
- **Blocker 1:** Description
  - Status: [Active/Resolved]
  - Resolution: How it was handled

### 💡 Key Learnings
- Learning 1
- Learning 2

### 📝 Next Session
- **Priority 1:** Task description
- **Priority 2:** Task description
- **Dependencies:** What needs to happen first

### 🔗 Related Updates
- Updated: [[current-status]]
- Updated: [[QUICK_RESUME]]
- Updated: [[completed]]

---
```

---

## ✅ Completed Task Template

Add to the **TOP** of [completed.md](completed.md):

```markdown
## [Date] - [Task Title]

**Phase:** [[phase-X|Phase X]]
**Milestone:** MX.Y
**Duration:** [X] hours
**Developer:** [Name]

### What Was Done
[Brief description of the completed work]

### Impact
- Impact point 1
- Impact point 2

### Files Affected
- [[file1]] - Created/Modified
- [[file2]] - Created/Modified

### Metrics
- **Progress:** X% → Y%
- **Milestone:** Status change

### Verification
- [ ] Tests passing
- [ ] Documentation updated
- [ ] Planning files updated

**Session:** [[session-log#Session N]]

---
```

---

## 🚧 Blocker Template

Add to [blockers.md](blockers.md):

```markdown
## Blocker #[N]: [Title]

**Date Reported:** YYYY-MM-DD
**Reported By:** [Name]
**Phase:** [[phase-X|Phase X]]
**Priority:** 🔴 Critical / 🟡 High / 🟢 Medium / 🔵 Low
**Status:** 🔴 Active / 🟡 In Progress / 🟢 Resolved

### Description
[Clear description of the blocker]

### Impact
- What is blocked?
- What is the project impact?
- What is the severity?

### Root Cause
[Analysis of why this blocker exists]

### Attempted Solutions
1. **Attempt 1:** Description
   - Result: Success/Failure
   - Reason: Why it worked/didn't work

### Resolution Path
- [ ] Step 1
- [ ] Step 2
- [ ] Step 3

### Workaround
[Temporary workaround if available]

### Resolution
**Date Resolved:** YYYY-MM-DD
**Solution:** [How it was resolved]
**Verification:** [How we confirmed it's fixed]

### Learnings
- Learning 1
- Learning 2

---
```

---

## 🎯 Milestone Template

Add to phase files (e.g., [phase-2-code-execution.md](phase-2-code-execution.md)):

```markdown
### Milestone MX.Y: [Title]

**Status:** 🟢 Active / ✅ Complete / 🔵 Planned / 🔴 Blocked
**Target Date:** YYYY-MM-DD
**Actual Date:** YYYY-MM-DD (if complete)
**Priority:** Critical / High / Medium / Low

#### Objectives
- Objective 1
- Objective 2
- Objective 3

#### Success Criteria
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

#### Tasks
- [x] Task 1 ✅
- [ ] Task 2 🟢
- [ ] Task 3 ⏸️

#### Dependencies
- Depends on: [[milestone-reference|MX.Y]]
- Blocks: [[milestone-reference|MX.Z]]

#### Deliverables
- [ ] Deliverable 1
- [ ] Deliverable 2

#### Progress
- **Started:** YYYY-MM-DD
- **Current:** X% complete
- **Completed:** YYYY-MM-DD (if done)

#### Notes
[Additional context or notes]

---
```

---

## 📋 Phase Planning Template

For new phase files:

```markdown
# Phase [X]: [Phase Name]

> **Navigation:** [[INDEX]] • [[roadmap]] • [[current-status]]
> **Tags:** #phaseX #planning #active
> **Status:** 🟢 Active / 🔵 Planned / ✅ Complete
> **Duration:** [X] weeks
> **Target:** YYYY-MM-DD to YYYY-MM-DD

---

## 🎯 Phase Overview

### Objectives
[High-level goals for this phase]

### Scope
- In scope: What this phase includes
- Out of scope: What is deferred

### Success Criteria
- [ ] Success criterion 1
- [ ] Success criterion 2

---

## 📅 Timeline

### Week 1: [Focus Area]
- Task 1
- Task 2

### Week 2: [Focus Area]
- Task 1
- Task 2

### Week 3: [Focus Area] (if applicable)
- Task 1
- Task 2

---

## 🎯 Milestones

### Milestone MX.1: [Title]
[Use Milestone Template]

### Milestone MX.2: [Title]
[Use Milestone Template]

---

## 🔧 Technical Details

### Architecture Changes
[What architectural changes are needed]

### Dependencies
- **External:** List external dependencies
- **Internal:** List internal dependencies

### Risk Assessment
| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Risk 1 | High/Med/Low | High/Med/Low | Mitigation strategy |

---

## 📊 Progress Tracking

### Overall Progress
```
Week 1  ████████████████████  100%
Week 2  ██░░░░░░░░░░░░░░░░░░   10%
Week 3  ░░░░░░░░░░░░░░░░░░░░    0%
```

### Milestone Status
- [x] MX.1: Complete ✅
- [ ] MX.2: In Progress 🟢
- [ ] MX.3: Planned 🔵

---

## 🔗 Related Documents
- [[ARCHITECTURE_V2]] - Architecture reference
- [[roadmap]] - Project timeline
- [[current-status]] - Current state

---
```

---

## 📊 Architecture Decision Record Template

For documenting architectural decisions:

```markdown
# ADR [N]: [Decision Title]

> **Date:** YYYY-MM-DD
> **Status:** Proposed / Accepted / Deprecated / Superseded
> **Decision Maker:** [Name]
> **Phase:** [[phase-X|Phase X]]

---

## Context

[Describe the context and problem statement]

---

## Decision

[State the decision clearly]

---

## Rationale

### Why This Decision
1. Reason 1
2. Reason 2
3. Reason 3

### Alternatives Considered

#### Alternative 1: [Name]
- **Pros:**
  - Pro 1
  - Pro 2
- **Cons:**
  - Con 1
  - Con 2
- **Why Rejected:** Explanation

#### Alternative 2: [Name]
- **Pros:** List
- **Cons:** List
- **Why Rejected:** Explanation

---

## Consequences

### Positive
- Consequence 1
- Consequence 2

### Negative
- Consequence 1
- Consequence 2

### Neutral
- Consequence 1

---

## Implementation

### Requirements
- Requirement 1
- Requirement 2

### Timeline
- **Start:** YYYY-MM-DD
- **Complete:** YYYY-MM-DD

---

## References
- Link 1
- Link 2
- [[related-file]]

---
```

---

## 🎨 Visual Diagram Template

For adding diagrams to files:

```markdown
### [Diagram Title]

```mermaid
graph TB
    A[Start] --> B{Decision}
    B -->|Yes| C[Action 1]
    B -->|No| D[Action 2]

    style A fill:#2ecc71,stroke:#27ae60,color:#fff
    style B fill:#f39c12,stroke:#e67e22,color:#fff
\```

**Description:** [What this diagram shows]
```

---

## 📈 Progress Update Template

For updating progress in multiple files:

```markdown
### Quick Update Checklist

When completing a task:
1. [ ] Update [[session-log]] with session entry
2. [ ] Add entry to [[completed]]
3. [ ] Update progress % in [[current-status]]
4. [ ] Update task status in [[phase-X-file]]
5. [ ] Update [[QUICK_RESUME]] with next task
6. [ ] Check if milestone complete in [[roadmap]]

When hitting a blocker:
1. [ ] Add entry to [[blockers]]
2. [ ] Update blocker count in [[current-status]]
3. [ ] Note in [[QUICK_RESUME]] issues section
4. [ ] Document in [[session-log]]

When changing phases:
1. [ ] Mark phase complete in [[roadmap]]
2. [ ] Update phase number in [[current-status]]
3. [ ] Update [[QUICK_RESUME]] with new phase
4. [ ] Create/read new phase file
5. [ ] Update [[INDEX]] if needed
```

---

## 🔗 Link Reference Template

Standard way to reference files:

```markdown
### Internal Links
- [[file-name]] - Simple link
- [[file-name|Display Text]] - Link with custom text
- [[file-name#section]] - Link to specific section
- [[file-name#section|Custom Text]] - Section with custom text

### External Links
- [Display Text](https://url.com) - External link
- [File Reference](../path/to/file.md) - Relative file link

### Tags
#tag1 #tag2 #category/subcategory
```

---

## 📝 Status Indicators

Standard symbols and their meanings:

```markdown
### Emoji Status Indicators
- ✅ Complete
- 🟢 Active/In Progress
- 🔵 Planned/Pending
- 🟡 Caution/Review
- 🔴 Blocked/Critical
- ⏸️ Paused
- 🚀 Ready to Start
- 💡 Idea/Concept
- 🚧 Under Construction
- 📊 Metrics/Data
- 🎯 Goal/Target
- 🔧 Technical
- 📝 Documentation
- 🔍 Investigation

### Progress Bars
████████████████████ 100%
████████████░░░░░░░░  60%
██░░░░░░░░░░░░░░░░░░  10%
░░░░░░░░░░░░░░░░░░░░   0%

### Checkboxes
- [ ] Not started
- [x] Complete
- [~] In progress (non-standard, use description)
```

---

## 🎯 Metadata Template

Standard metadata for all files:

```markdown
---
title: [File Title]
tags: [tag1, tag2, tag3]
date_created: YYYY-MM-DD
date_updated: YYYY-MM-DD
phase: [phase-X]
status: [active/complete/planned]
priority: [critical/high/medium/low]
---
```

---

## 💬 Comment Template

For adding comments or notes:

```markdown
> [!NOTE]
> This is an informational note

> [!TIP]
> This is a helpful tip

> [!IMPORTANT]
> This is important information

> [!WARNING]
> This is a warning

> [!CAUTION]
> This requires caution
```

---

## 🔄 Update Log Template

For tracking file updates:

```markdown
## Update History

| Date | Update | Changed By | Impact |
|------|--------|------------|--------|
| YYYY-MM-DD | Description | Name | High/Med/Low |
| YYYY-MM-DD | Description | Name | High/Med/Low |
```

---

## 📋 Task Checklist Template

For detailed task tracking:

```markdown
## Task: [Task Title]

**Status:** 🟢 Active
**Assigned:** [Name]
**Due:** YYYY-MM-DD
**Priority:** High
**Dependencies:** [[task-ref]], [[task-ref2]]

### Subtasks
- [ ] Subtask 1
  - [ ] Sub-subtask 1.1
  - [ ] Sub-subtask 1.2
- [ ] Subtask 2
- [ ] Subtask 3

### Acceptance Criteria
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

### Notes
[Additional notes or context]

### Time Tracking
- **Estimated:** X hours
- **Actual:** Y hours
```

---

## 🎨 Styling Guidelines

### Headers
- `#` - Document title (once per file)
- `##` - Major sections
- `###` - Subsections
- `####` - Sub-subsections (use sparingly)

### Emphasis
- **Bold** for important terms or actions
- *Italic* for emphasis or foreign terms
- `Code` for file paths, commands, code
- > Quote blocks for important notes

### Lists
- Unordered lists for related items
- Ordered lists for sequential steps
- Checklists for actionable items

---

## 🔗 Navigation Footer Template

Add to bottom of files:

```markdown
---

**📍 Location:** [[INDEX]] > [[current-section]] > This File
**🔗 Related:** [[file1]] • [[file2]] • [[file3]]
**⬅️ Previous:** [[previous-file]] | **➡️ Next:** [[next-file]]
```

---

## 📊 Dashboard Template

For status dashboards:

```markdown
## 📊 Dashboard

### Quick Stats
| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Progress | X% | 100% | 🟢 |
| Tasks Complete | X/Y | Y | 🟢 |
| Active Blockers | N | 0 | 🔴 |

### Recent Activity
- YYYY-MM-DD: Activity 1
- YYYY-MM-DD: Activity 2
- YYYY-MM-DD: Activity 3

### Next Milestones
1. **MX.Y** - Target: YYYY-MM-DD (X days)
2. **MX.Z** - Target: YYYY-MM-DD (Y days)
```

---

## ✅ Template Checklist

When creating a new planning file:
- [ ] Use file header template
- [ ] Add Obsidian navigation links
- [ ] Add appropriate tags
- [ ] Include last updated date
- [ ] Link from [[INDEX]]
- [ ] Link to related files
- [ ] Add to [[WORKFLOW]] if relevant
- [ ] Follow naming conventions
- [ ] Use consistent formatting
- [ ] Add to git

---

**📝 Use these templates to maintain consistency across all planning files**
**🔗 Link back: [[INDEX]] • [[WORKFLOW]] • [[QUICK_RESUME]]**
