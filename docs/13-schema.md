# Task 4: schema (JSON-LD)

Last updated 1 December 2026. Code: `tools/schema_graph.py` (used by `build.py`, and passed through to the React app). Validation: `python3 tests/check_schema.py dist/qa`.

## How it fits together

Every page carries **one** `<script type="application/ld+json">` with an `@graph`. Every node points back to one master entity, `https://aviteushealthcare.co.uk/#organisation`, by `@id`, so search engines and AI assistants see one business, not 34 separate claims.

| Node | `@id` | On which pages | Key properties |
|---|---|---|---|
| `EmploymentAgency` (a `LocalBusiness` subtype) | `/#organisation` | Every page | name, legalName, url, logo, address, `geo` (51.586254, -0.308263, from postcodes.io), telephone, email, foundingDate 2021-04-15, `identifier` (Companies House 13337393, ICO ZB303299), `sameAs` (LinkedIn, Facebook, Instagram, Companies House), `contactPoint`, `openingHoursSpecification` 24/7 and `areaServed` United Kingdom (both only while those claims are approved), `knowsAbout` |
| `ImageObject` | `/#logo` | Every page | Logo URL, caption, width and height as `QuantitativeValue` |
| `WebSite` | `/#website` | Every page | name, url, publisher, inLanguage en-GB |
| `WebPage`, `FAQPage`, `AboutPage`, `ContactPage` or `CollectionPage` | `{url}#webpage` | Every page | name, description, isPartOf, about, publisher, `dateModified` (the visible "Last updated" date), breadcrumb |
| `FAQPage` (separate node) | `{url}#faq` | About and Contact | Questions from the visible FAQ only |
| `BreadcrumbList` | `{url}#breadcrumb` | Every page except home | Matches the visible breadcrumb |
| `Service` | `{url}#service` | Hire staff, urgent cover, temporary staffing, agency nurses, 3 sector pages | name, serviceType, provider, areaServed, audience |
| `Article` | `{url}#article` | 7 guides | headline, description, author, publisher, image, datePublished, dateModified |
| `HowTo` | `{url}#howto` | How to become an agency HCA | 8 steps, taken from the visible numbered list |

FAQ and HowTo markup is generated **from the visible page**, after unapproved claims are removed, so the schema can never say more than the page does. Google now shows FAQ rich results for only a limited set of sites, and has retired HowTo rich results. Both are kept because they still help machines parse the content, as the brief notes.

## Deliberately not included

| Markup | Why not |
|---|---|
| `WebSite` + `SearchAction` | The site has no search, and Google retired the sitelinks search box in November 2024. Adding it would describe a feature that does not exist |
| `aggregateRating`, `Review` | No genuine, verifiable reviews on file. Fake or self-written review markup breaks Google's rules and the DMCC Act 2024 |
| `Person` authors (`jobTitle`, `knowsAbout`, `sameAs`) | **Needs client input:** names, roles and credentials of the people who write and review the guides. Until then `author` is the Organization, which Google accepts |
| `JobPosting` | No live vacancies with pay, location and dates. Job pages describe roles, not openings |
| `Product`, `Offer` | No published prices (rates are agreed per client) |
| `VideoObject` | No videos yet |
| `Person` for the team | The team section is held back (`team` claim) until the client approves it |

## Validation

| Check | Tool | Result |
|---|---|---|
| Every node and property exists in schema.org, with valid value types | `schema-dts` 1.1.2 (Google's schema.org types) + TypeScript 5.6.3, strict mode | **Pass: 34 of 34 graphs** in `dist/qa` and in the pre-rendered `lovable-app/dist` |
| Google rich-result required fields (Article, FAQPage, BreadcrumbList, Organization) | `tests/check_schema.py` | **Pass** |
| Every `@id` reference resolves inside its page | `tests/check_schema.py` | **Pass** |
| Rich Results Test and Schema Markup Validator | Google's and schema.org's online tools | **Run after launch.** They need a public URL, and the site is not live. Paste any built page's HTML into the Schema Markup Validator's code tab in the meantime |

Two problems found and fixed during validation: the logo's width and height were plain numbers instead of `QuantitativeValue`, and pages were typed as two things at once (`["AboutPage","FAQPage"]`), which is ambiguous.

## Example: the agency nurses page

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "EmploymentAgency",
      "@id": "https://aviteushealthcare.co.uk/#organisation",
      "name": "Aviteus Healthcare",
      "legalName": "Aviteus Healthcare Ltd",
      "url": "https://aviteushealthcare.co.uk/",
      "logo": {
        "@id": "https://aviteushealthcare.co.uk/#logo"
      },
      "image": {
        "@id": "https://aviteushealthcare.co.uk/#logo"
      },
      "description": "Healthcare staffing agency supplying agency nurses, healthcare assistants, senior carers and support workers to care homes, supported living and mental health services.",
      "telephone": "+44 20 3488 8172",
      "email": "info@aviteushealthcare.co.uk",
      "foundingDate": "2021-04-15",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Suite 5, 3rd Floor, Alpha House, 296 Kenton Road",
        "addressLocality": "Harrow",
        "addressRegion": "London",
        "postalCode": "HA3 8DD",
        "addressCountry": "GB"
      },
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 51.586254,
        "longitude": -0.308263
      },
      "identifier": [
        {
          "@type": "PropertyValue",
          "propertyID": "Companies House company number",
          "value": "13337393"
        },
        {
          "@type": "PropertyValue",
          "propertyID": "ICO registration number",
          "value": "ZB303299"
        }
      ],
      "knowsAbout": [
        "Agency nursing",
        "Healthcare assistants",
        "Support workers",
        "Care home staffing",
        "Supported living staffing",
        "Mental health staffing",
        "Temporary staffing"
      ],
      "sameAs": [
        "https://www.linkedin.com/company/aviteus-healthcare",
        "https://www.facebook.com/Aviteus-Healthcare-105692805507912",
        "https://www.instagram.com/aviteus_healthcare/",
        "https://find-and-update.company-information.service.gov.uk/company/13337393"
      ],
      "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "customer service",
        "telephone": "+44 20 3488 8172",
        "email": "info@aviteushealthcare.co.uk",
        "availableLanguage": "en-GB",
        "areaServed": "GB",
        "hoursAvailable": {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
          ],
          "opens": "00:00",
          "closes": "23:59"
        }
      },
      "openingHoursSpecification": {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": [
          "Monday",
          "Tuesday",
          "Wednesday",
          "Thursday",
          "Friday",
          "Saturday",
          "Sunday"
        ],
        "opens": "00:00",
        "closes": "23:59"
      },
      "areaServed": {
        "@type": "Country",
        "name": "United Kingdom"
      }
    },
    {
      "@type": "ImageObject",
      "@id": "https://aviteushealthcare.co.uk/#logo",
      "url": "https://aviteushealthcare.co.uk/images/logo.png",
      "contentUrl": "https://aviteushealthcare.co.uk/images/logo.png",
      "caption": "Aviteus Healthcare logo",
      "width": {
        "@type": "QuantitativeValue",
        "value": 454,
        "unitText": "px"
      },
      "height": {
        "@type": "QuantitativeValue",
        "value": 236,
        "unitText": "px"
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://aviteushealthcare.co.uk/#website",
      "url": "https://aviteushealthcare.co.uk/",
      "name": "Aviteus Healthcare",
      "publisher": {
        "@id": "https://aviteushealthcare.co.uk/#organisation"
      },
      "inLanguage": "en-GB"
    },
    {
      "@type": "FAQPage",
      "@id": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/#webpage",
      "url": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/",
      "name": "Nursing Agency: RGN, RMN & RNLD Nurses | Aviteus",
      "description": "Agency RGN, RMN and RNLD nurses for nursing homes, mental health and learning disability services. Request a nurse online or call 020 3488 8172.",
      "inLanguage": "en-GB",
      "isPartOf": {
        "@id": "https://aviteushealthcare.co.uk/#website"
      },
      "about": [
        {
          "@id": "https://aviteushealthcare.co.uk/#organisation"
        },
        {
          "@id": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/#service"
        }
      ],
      "publisher": {
        "@id": "https://aviteushealthcare.co.uk/#organisation"
      },
      "dateModified": "2026-12-01",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "Can an agency nurse be nurse in charge?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Yes, if you book them for that role and they have the experience. Tell us when you book, so we choose a nurse who has led shifts in a similar service, and brief them on your medication systems, escalation routes and who is on call."
          }
        },
        {
          "…": "4 more questions, generated from the visible FAQ"
        }
      ],
      "breadcrumb": {
        "@id": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/#breadcrumb"
      }
    },
    {
      "@type": "BreadcrumbList",
      "@id": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/#breadcrumb",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "name": "Home",
          "item": "https://aviteushealthcare.co.uk/"
        },
        {
          "@type": "ListItem",
          "position": 2,
          "name": "Hire staff",
          "item": "https://aviteushealthcare.co.uk/hire-staff/"
        },
        {
          "@type": "ListItem",
          "position": 3,
          "name": "Agency nurses",
          "item": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/"
        }
      ]
    },
    {
      "@type": "Service",
      "@id": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/#service",
      "name": "Agency nurses (RGN, RMN, RNLD)",
      "serviceType": "Agency nursing",
      "description": "Agency RGN, RMN and RNLD nurses for nursing homes, mental health and learning disability services. Request a nurse online or call 020 3488 8172.",
      "provider": {
        "@id": "https://aviteushealthcare.co.uk/#organisation"
      },
      "url": "https://aviteushealthcare.co.uk/hire-staff/nursing-staff/",
      "audience": {
        "@type": "BusinessAudience",
        "audienceType": "Care providers"
      },
      "areaServed": {
        "@type": "Country",
        "name": "United Kingdom"
      }
    }
  ]
}
```
