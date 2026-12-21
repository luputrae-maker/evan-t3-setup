# Real browser axe checks (local adaptation)
Primary API: https://github.com/dequelabs/axe-core-npm/tree/develop/packages/playwright
Only use if @playwright/test and @axe-core/playwright are already installed in the target project. Example to adapt, not a script executed during installation:
```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
test('scoped page state accessibility', async ({ page }) => {
  await page.goto('http://127.0.0.1:3000/'); // authorized local app only
  await expect(page.locator('main')).toBeVisible();
  // Exercise the specific state first, e.g. open the dialog or submit invalid input.
  const result = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  console.log(JSON.stringify({ violations: result.violations, incomplete: result.incomplete }, null, 2));
  expect(result.violations).toEqual([]);
});
```
Verify tags/API against the project's installed axe version. This filtered scan omits best-practice/AAA rules; report configuration and exclusions. Do not silently exclude troublesome nodes. Inspect frames, shadow DOM and third-party widgets as applicable; document anything unreachable. Confirm known test fixtures can produce a violation when validating an existing harness, without breaking production UI. Review incomplete items manually. Test each important dynamic state separately. Browser inspection and axe execution may require parent tools: the read-only accessibility-review agent has no browser or shell tool. If no browser integration exists, supply instructions and mark runtime checks not performed. Prefer an already installed browser extension; never silently install dependencies or inject remote code.
