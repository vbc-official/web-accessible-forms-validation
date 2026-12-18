#!/usr/bin/env python3
"""Python runner and input validator for web-accessible-forms-validation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "007",
  "slug": "web-accessible-forms-validation",
  "title": "Accessible Complex Forms with Schema Validation",
  "description": "Builds WCAG 2.2 AA compliant multi-field and multi-step forms with schema-driven validation, accessible error announcements, keyboard navigation, and reliable dirty/submit state handling.",
  "category": "Frontend & Web Engineering",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Form Fields & Rules",
      "detail": "Complete field list, types, cross-field dependencies, conditional visibility, and validation constraints."
    },
    {
      "field": "Form & Schema Stack",
      "detail": "Form library (e.g., React Hook Form, Formik, native) and schema validator (Zod, Valibot, Yup)."
    },
    {
      "field": "Submission & Error Contract",
      "detail": "API/Server Action endpoint, optimistic vs. blocking behavior, and server validation error payload shape."
    },
    {
      "field": "Accessibility Target",
      "detail": "Target compliance level (WCAG 2.1/2.2 AA) and screen-reader/keyboard support requirements."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Model the Schema and Derived Types",
      "actions": [
        "Author a shared validation schema covering field formats, `refine`/`superRefine` cross-field rules, and coerced number/date transforms.",
        "Infer TypeScript input and output types directly from the schema to prevent type drift."
      ]
    },
    {
      "stepTitle": "Build Accessible Field Primitives",
      "actions": [
        "Generate stable unique IDs with `useId()` to link `<label>`, `<input>`, helper text, and error `<p>` via `aria-describedby`.",
        "Set `aria-invalid={Boolean(error)}` and group related checkboxes/radios inside `<fieldset>` with `<legend>`."
      ]
    },
    {
      "stepTitle": "Configure Validation Timing and Focus Management",
      "actions": [
        "Configure validation to trigger on blur/touched and revalidate on change after first error.",
        "On failed submit, move focus to the first invalid field (or an accessible error summary banner with jump links)."
      ]
    },
    {
      "stepTitle": "Wire Async Validation, Field Arrays, and Server Errors",
      "actions": [
        "Use stable unique keys (never array index) for dynamic field arrays (`useFieldArray`) to preserve input focus and state.",
        "Map server-side 422/400 field errors back onto form fields via `setError` and announce form-level errors in an `aria-live='polite'` region."
      ]
    },
    {
      "stepTitle": "Test Keyboard, Screen Reader, and Edge Cases",
      "actions": [
        "Navigate the entire form using only `Tab`, `Shift+Tab`, `Space`, `Arrow` keys, and `Enter`.",
        "Verify double-submit prevention (`isSubmitting` disabled/aria-disabled state) and unsaved-changes confirmation if required."
      ]
    }
  ],
  "rules": [
    "Error Announcement Rule: inline field errors require `aria-describedby` pointing to the error ID; async/submit summaries require `role='alert'` or `aria-live='polite'`.",
    "Submit Button Rule: prefer `aria-disabled={isSubmitting}` or loading indicator over removing focusable buttons mid-interaction without feedback.",
    "No Hint-Only Labels: never use an input hint attribute as a substitute for `<label>`."
  ],
  "pitfalls": [
    "Using array index as the React `key` in dynamic field rows, causing values and error messages to shift to wrong rows on deletion.",
    "Validating aggressively `onChange` before the user finishes typing an email or password, causing screen-reader announcement spam.",
    "Setting `disabled` on a field while expecting its value to be included in native `FormData` submission."
  ],
  "checklist": [
    "Shared Zod/Valibot schema with cross-field validation and inferred TypeScript types.",
    "Reusable accessible FormField wrapper (`useId`, `aria-describedby`, `aria-invalid`).",
    "First-error focus management and server error mapping.",
    "Automated accessibility and keyboard submission test cases."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
