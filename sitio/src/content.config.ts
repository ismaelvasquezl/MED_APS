import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';
import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';
import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';

// Campos propios de MedicAPS. Son opcionales aquí porque las páginas
// institucionales (inicio, gobernanza) no los usan. Las reglas estrictas
// para escenarios y fichas las aplica scripts/exportar_sitio.py antes
// de que el contenido llegue a esta carpeta.
const fuente = z.object({
	id: z.string(),
	titulo: z.string(),
	sigla: z.string().optional(),
	emisor: z.string().optional(),
	tipo_norma: z.string().optional(),
	anio: z.number().int().optional(),
	url: z.string().url(),
	fecha_consulta: z.coerce.date(),
});

// Flujos de consulta guiada: un JSON por escenario en src/content/flujos/.
// Cada nodo es una pregunta cerrada o un resultado. Las referencias
// entre nodos y a fuentes se comprueban al compilar (ConsultaGuiada.astro):
// un flujo roto no se publica.
const opcion = z.object({ etiqueta: z.string(), siguiente: z.string() });
const paso = z.object({ texto: z.string(), fuente: z.string().optional() });
const nodo = z.discriminatedUnion('tipo', [
	z.object({
		tipo: z.literal('pregunta'),
		texto: z.string(),
		ayuda: z.string().optional(),
		fuente: z.string().optional(),
		opciones: z.array(opcion).min(2),
	}),
	z.object({
		tipo: z.literal('resultado'),
		nivel: z.enum(['urgencia', 'derivar', 'aps', 'informacion', 'pendiente']),
		titulo: z.string(),
		texto: z.string().optional(),
		pasos: z.array(paso).default([]),
		fuentes: z.array(z.string()).default([]),
	}),
]);

export const collections = {
	flujos: defineCollection({
		loader: glob({ pattern: '*.json', base: './src/content/flujos' }),
		schema: z.object({
			titulo: z.string(),
			demostracion: z.boolean().default(false),
			estado_verificacion: z.enum(['verificado', 'parcial', 'borrador', 'desactualizado']),
			inicio: z.string(),
			fuentes: z.array(fuente).default([]),
			nodos: z.record(z.string(), nodo),
		}),
	}),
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
