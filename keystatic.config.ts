import { config, fields, singleton, collection } from '@keystatic/core';

const days = [
  { label: 'Monday', value: 'Monday' },
  { label: 'Tuesday', value: 'Tuesday' },
  { label: 'Wednesday', value: 'Wednesday' },
  { label: 'Thursday', value: 'Thursday' },
  { label: 'Friday', value: 'Friday' },
  { label: 'Saturday', value: 'Saturday' },
  { label: 'Sunday', value: 'Sunday' },
];

export default config({
  // 'local' edits files on your machine during `npm run dev`.
  // Switch to 'github' (docs/client-editing.md) when the client should edit.
  storage: { kind: 'local' },
  ui: { brand: { name: 'Site editor' } },
  singletons: {
    business: singleton({
      label: 'Business info',
      path: 'src/data/business',
      format: { data: 'json' },
      schema: {
        name: fields.text({ label: 'Business name', validation: { isRequired: true } }),
        tagline: fields.text({ label: 'Tagline' }),
        description: fields.text({ label: 'Short description (used in search results)', multiline: true }),
        schemaType: fields.select({
          label: 'Business type (for Google)',
          options: [
            { label: 'Local business', value: 'LocalBusiness' },
            { label: 'Cafe or coffee shop', value: 'CafeOrCoffeeShop' },
            { label: 'Restaurant', value: 'Restaurant' },
            { label: 'Bakery', value: 'Bakery' },
            { label: 'Store', value: 'Store' },
            { label: 'Health and beauty', value: 'HealthAndBeautyBusiness' },
            { label: 'Professional service', value: 'ProfessionalService' },
            { label: 'Home and construction', value: 'HomeAndConstructionBusiness' },
          ],
          defaultValue: 'LocalBusiness',
        }),
        phone: fields.text({ label: 'Phone (as shown on Google Business Profile)' }),
        email: fields.text({ label: 'Email' }),
        street: fields.text({ label: 'Street address' }),
        city: fields.text({ label: 'City' }),
        region: fields.text({ label: 'State' }),
        postalCode: fields.text({ label: 'ZIP' }),
        country: fields.text({ label: 'Country code', defaultValue: 'US' }),
        serviceArea: fields.text({ label: 'Service area (if they travel to customers)' }),
        mapsUrl: fields.url({ label: 'Google Maps link (from their Business Profile)' }),
        priceRange: fields.text({ label: 'Price range, e.g. $$' }),
        primaryAction: fields.object({
          label: fields.text({ label: 'Main button label (says what happens, e.g. "Book a table")' }),
          href: fields.text({ label: 'Main button link', defaultValue: '/contact' }),
        }, { label: 'Main action' }),
        hours: fields.array(
          fields.object({
            days: fields.multiselect({ label: 'Days', options: days }),
            opens: fields.text({ label: 'Opens (24h, e.g. 07:00)' }),
            closes: fields.text({ label: 'Closes (24h, e.g. 15:00)' }),
          }),
          { label: 'Hours', itemLabel: (p) => `${p.fields.days.value.join(', ')} ${p.fields.opens.value}-${p.fields.closes.value}` },
        ),
        hoursNote: fields.text({ label: 'Hours note (holidays, by appointment)' }),
        socials: fields.array(fields.url({ label: 'Profile URL' }), { label: 'Social profiles', itemLabel: (p) => p.value ?? '' }),
        formAction: fields.url({ label: 'Contact form endpoint (leave empty to use Netlify Forms)' }),
      },
    }),
    home: singleton({
      label: 'Home page',
      path: 'src/data/home',
      format: { data: 'json' },
      schema: {
        seoTitle: fields.text({ label: 'Search title (about 55 characters)' }),
        seoDescription: fields.text({ label: 'Search description (about 150 characters)', multiline: true }),
        headline: fields.text({ label: 'Headline' }),
        intro: fields.text({ label: 'Intro', multiline: true }),
        faqs: fields.array(
          fields.object({ question: fields.text({ label: 'Question' }), answer: fields.text({ label: 'Answer', multiline: true }) }),
          { label: 'FAQs', itemLabel: (p) => p.fields.question.value },
        ),
      },
    }),
  },
  collections: {
    services: collection({
      label: 'Services or menu items',
      slugField: 'title',
      path: 'src/data/services/*',
      format: { data: 'json' },
      schema: {
        title: fields.slug({ name: { label: 'Name' } }),
        summary: fields.text({ label: 'Summary', multiline: true }),
        price: fields.text({ label: 'Price (optional)' }),
        order: fields.integer({ label: 'Sort order', defaultValue: 0 }),
      },
    }),
  },
});
