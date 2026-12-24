// tests/component/App.spec.ts
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import App from '@/App.vue'
import { router } from '@/app/router'

describe('App', () => {
  it('muestra la vista de inicio en la ruta raíz y alterna el estado', async () => {
    await router.push('/')
    await router.isReady()
    const wrapper = mount(App, { global: { plugins: [router] } })

    expect(wrapper.get('h1').text()).toContain('Plantilla Frontend SPA')
    expect(wrapper.get('strong').text()).toBe('Operacional')

    await wrapper.get('button').trigger('click')
    expect(wrapper.get('strong').text()).toBe('En Mantenimiento')
  })
})
