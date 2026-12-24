// tests/component/BaseButton.spec.ts
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import BaseButton from '@/shared/ui/BaseButton.vue'

describe('BaseButton', () => {
  it('renderiza el slot con los valores por defecto', () => {
    const wrapper = mount(BaseButton, { slots: { default: 'Guardar' } })
    expect(wrapper.text()).toBe('Guardar')
    expect(wrapper.attributes('type')).toBe('button')
    expect(wrapper.classes()).toContain('base-btn--primary')
  })

  it('emite un único click por pulsación', async () => {
    const wrapper = mount(BaseButton)
    await wrapper.trigger('click')
    expect(wrapper.emitted('click')).toHaveLength(1)
  })

  it('no emite click cuando está deshabilitado', async () => {
    const wrapper = mount(BaseButton, { props: { disabled: true } })
    await wrapper.trigger('click')
    expect(wrapper.emitted('click')).toBeUndefined()
  })
})
