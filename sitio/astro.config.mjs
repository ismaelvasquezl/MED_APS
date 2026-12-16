// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// Sitio publicado en https://ismaelvasquezl.github.io/MedicAPS
export default defineConfig({
	site: 'https://ismaelvasquezl.github.io',
	base: '/MedicAPS',
	integrations: [
		starlight({
			title: 'MedicAPS',
			description:
				'Rutas de acción para médicos de atención primaria en Chile, con la fuente oficial a la vista.',
			defaultLocale: 'root',
			locales: { root: { label: 'Español', lang: 'es-CL' } },
			customCss: ['./src/styles/medicaps.css'],
			components: {
				SiteTitle: './src/components/SiteTitle.astro',
				PageTitle: './src/components/PageTitle.astro',
			},
			social: [
				{ icon: 'github', label: 'Repositorio en GitHub', href: 'https://github.com/ismaelvasquezl/MedicAPS' },
			],
			editLink: { baseUrl: 'https://github.com/ismaelvasquezl/MedicAPS/issues/new?title=Error%20en%20' },
			lastUpdated: false,
			sidebar: [
				{ label: 'Inicio', link: '/' },
				{ label: 'Escenarios', items: [
						{ label: 'HTA en 15 años y más', link: '/escenarios/hta-adulto/' },
						{ label: 'Cómo funciona (demo)', link: '/escenarios/demostracion/' },
						{ label: 'Próximamente', link: '/escenarios/' },
					] },
				{
					label: 'Referencia',
					items: [
						{ label: 'Fuentes oficiales', link: '/referencia/fuentes-oficiales/' },
						{ label: 'Gobernanza', link: '/referencia/gobernanza/' },
						{ label: 'Aviso legal y privacidad', link: '/referencia/aviso-legal/' },
					],
				},
			],
		}),
	],
});
