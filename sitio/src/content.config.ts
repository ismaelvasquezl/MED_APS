import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';
import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';

// Campos propios de MedicAPS. Son opcionales aquí porque las páginas
// institucionales (inicio, gobernanza) no los usan. Las reglas estrictas
// para escenarios y fichas las aplica scripts/exportar_sitio.py antes
// de que el contenido llegue a esta carpeta.
const fuente = z.object({
	id: z.string(),
	titulo: z.string(),
	emisor: z.string().optional(),
	tipo_norma: z.string().optional(),
	anio: z.number().int().optional(),
	url: z.string().url(),
	fecha_consulta: z.coerce.date(),
});

export const collections = {
	i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),
	docs: defineCollection({
		loader: docsLoader(),
		schema: docsSchema({
			extend: z.object({
				estado_verificacion: z
					.enum(['verificado', 'parcial', 'borrador', 'desactualizado'])
					.optional(),
				fecha_verificacion: z.coerce.date().optional(),
				revisor_clinico: z.string().optional(),
				version: z.number().int().optional(),
				fuentes: z.array(fuente).optional(),
			}),
		}),
	}),
};
