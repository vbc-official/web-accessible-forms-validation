#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
