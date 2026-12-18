# Accessible Complex Forms with Schema Validation (Xây dựng Form Phức tạp Chuẩn Accessibility với Schema Validation)

> **Category / Danh mục:** Frontend & Web Engineering | **Repository:** `vbc-official/web-accessible-forms-validation` | **License:** MIT

- **EN:** Builds WCAG 2.2 AA compliant multi-field and multi-step forms with schema-driven validation, accessible error announcements, keyboard navigation, and reliable dirty/submit state handling.
- **VI:** **Xây dựng Form Phức tạp Chuẩn Accessibility với Schema Validation** - Phát triển form nhiều trường và nhiều bước đạt chuẩn WCAG 2.2 AA với schema validation, thông báo lỗi cho trình đọc màn hình, điều hướng bàn phím và quản lý trạng thái submit tin cậy.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Accessible Complex Forms with Schema Validation** (**Xây dựng Form Phức tạp Chuẩn Accessibility với Schema Validation**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Building checkout flows, onboarding wizards, account settings, or dynamic field-array forms.
- Wiring React Hook Form (or native FormData) with Zod/Valibot schemas for unified client and server validation.
- Remediating accessibility audit failures around missing labels, unannounced errors, or broken keyboard focus.
- Handling async uniqueness checks, dependent conditional fields, and server-returned field errors.

**Sample Prompts (EN / VI):**
- *"Use `web-accessible-forms-validation` to execute Accessible Complex Forms with Schema Validation for my current project."*
- *"Áp dụng skill `web-accessible-forms-validation` (Xây dựng Form Phức tạp Chuẩn Accessibility với Schema Validation) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Accessible Complex Forms with Schema Validation."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Every input must have a programmatic label (`<label for>` or `aria-label`), accessible error description (`aria-describedby`), and `aria-invalid` state.
- Use native HTML semantics (`<form>`, `<fieldset>`, `<legend>`, `<button type='submit'>`) before reaching for custom ARIA widgets.
- Validate on blur/submit first (`mode: 'onTouched'` or `'onBlur'`) to avoid screaming red errors while the user is still typing.
- Mirror client schema rules on the server; never rely on client-side validation for data integrity.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Form Fields & Rules** | Complete field list, types, cross-field dependencies, conditional visibility, and validation constraints. |
| **Form & Schema Stack** | Form library (e.g., React Hook Form, Formik, native) and schema validator (Zod, Valibot, Yup). |
| **Submission & Error Contract** | API/Server Action endpoint, optimistic vs. blocking behavior, and server validation error payload shape. |
| **Accessibility Target** | Target compliance level (WCAG 2.1/2.2 AA) and screen-reader/keyboard support requirements. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Form Fields & Rules": "<Complete field list, types, cross-field dependen>",
  "Form & Schema Stack": "<Form library (e.g., React Hook Form, Formik, nat>",
  "Submission & Error Contract": "<API/Server Action endpoint, optimistic vs. block>",
  "Accessibility Target": "<Target compliance level (WCAG 2.1/2.2 AA) and sc>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Model the Schema and Derived Types
  - Author a shared validation schema covering field formats, `refine`/`superRefine` cross-field rules, and coerced number/date transforms.
  - Infer TypeScript input and output types directly from the schema to prevent type drift.

### Step 2: Build Accessible Field Primitives
  - Generate stable unique IDs with `useId()` to link `<label>`, `<input>`, helper text, and error `<p>` via `aria-describedby`.
  - Set `aria-invalid={Boolean(error)}` and group related checkboxes/radios inside `<fieldset>` with `<legend>`.

### Step 3: Configure Validation Timing and Focus Management
  - Configure validation to trigger on blur/touched and revalidate on change after first error.
  - On failed submit, move focus to the first invalid field (or an accessible error summary banner with jump links).

### Step 4: Wire Async Validation, Field Arrays, and Server Errors
  - Use stable unique keys (never array index) for dynamic field arrays (`useFieldArray`) to preserve input focus and state.
  - Map server-side 422/400 field errors back onto form fields via `setError` and announce form-level errors in an `aria-live='polite'` region.

### Step 5: Test Keyboard, Screen Reader, and Edge Cases
  - Navigate the entire form using only `Tab`, `Shift+Tab`, `Space`, `Arrow` keys, and `Enter`.
  - Verify double-submit prevention (`isSubmitting` disabled/aria-disabled state) and unsaved-changes confirmation if required.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Error Announcement Rule: inline field errors require `aria-describedby` pointing to the error ID; async/submit summaries require `role='alert'` or `aria-live='polite'`.
- Submit Button Rule: prefer `aria-disabled={isSubmitting}` or loading indicator over removing focusable buttons mid-interaction without feedback.
- No Hint-Only Labels: never use an input hint attribute as a substitute for `<label>`.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using array index as the React `key` in dynamic field rows, causing values and error messages to shift to wrong rows on deletion.
- [!] Validating aggressively `onChange` before the user finishes typing an email or password, causing screen-reader announcement spam.
- [!] Setting `disabled` on a field while expecting its value to be included in native `FormData` submission.

### Verification Checklist
- [ ] Shared Zod/Valibot schema with cross-field validation and inferred TypeScript types.
- [ ] Reusable accessible FormField wrapper (`useId`, `aria-describedby`, `aria-invalid`).
- [ ] First-error focus management and server error mapping.
- [ ] Automated accessibility and keyboard submission test cases.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/web-accessible-forms-validation.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\web-accessible-forms-validation` (Windows) or `~/.gemini/config/plugins/web-accessible-forms-validation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/web-accessible-forms-validation/` into `.agents/skills/web-accessible-forms-validation` or `.claude/skills/web-accessible-forms-validation`.

### Repository Layout / Cấu trúc tệp
```text
web-accessible-forms-validation/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/web-accessible-forms-validation/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
