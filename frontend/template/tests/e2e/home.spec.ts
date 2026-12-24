// tests/e2e/home.spec.ts
import { expect, test } from '@playwright/test'

test('la página de inicio carga y permite alternar el estado', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('heading', { level: 1 })).toContainText('Plantilla Frontend SPA')
  await expect(page.getByText('Operacional')).toBeVisible()

  await page.getByRole('button', { name: 'Alternar Estado' }).click()
  await expect(page.getByText('En Mantenimiento')).toBeVisible()
})
