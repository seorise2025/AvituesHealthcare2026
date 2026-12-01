// Generated from the approved site copy by tools/html_to_react.py.
// Safe to edit by hand once the site lives in Lovable.
import { Link } from "react-router-dom";
import Seo from "@/components/Seo";

export default function FormProblem() {
  return (
    <>
      <Seo title="Your form did not send | Aviteus Healthcare" description="Something stopped your form from sending." path="/enquiry-problem/" noindex jsonLd={[{"@context": "https://schema.org", "@graph": [{"@type": "EmploymentAgency", "@id": "https://aviteushealthcare.co.uk/#organisation", "name": "Aviteus Healthcare", "legalName": "Aviteus Healthcare Ltd", "url": "https://aviteushealthcare.co.uk/", "logo": {"@id": "https://aviteushealthcare.co.uk/#logo"}, "image": {"@id": "https://aviteushealthcare.co.uk/#logo"}, "description": "Healthcare staffing agency supplying agency nurses, healthcare assistants, senior carers and support workers to care homes, supported living and mental health services.", "telephone": "+44 20 3488 8172", "email": "info@aviteushealthcare.co.uk", "foundingDate": "2021-04-15", "address": {"@type": "PostalAddress", "streetAddress": "Suite 5, 3rd Floor, Alpha House, 296 Kenton Road", "addressLocality": "Harrow", "addressRegion": "London", "postalCode": "HA3 8DD", "addressCountry": "GB"}, "geo": {"@type": "GeoCoordinates", "latitude": 51.586254, "longitude": -0.308263}, "identifier": [{"@type": "PropertyValue", "propertyID": "Companies House company number", "value": "13337393"}, {"@type": "PropertyValue", "propertyID": "ICO registration number", "value": "ZB303299"}], "knowsAbout": ["Agency nursing", "Healthcare assistants", "Support workers", "Care home staffing", "Supported living staffing", "Mental health staffing", "Temporary staffing"], "sameAs": ["https://www.linkedin.com/company/aviteus-healthcare", "https://www.facebook.com/Aviteus-Healthcare-105692805507912", "https://www.instagram.com/aviteus_healthcare/", "https://find-and-update.company-information.service.gov.uk/company/13337393"], "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": "+44 20 3488 8172", "email": "info@aviteushealthcare.co.uk", "availableLanguage": "en-GB", "areaServed": "GB", "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}}, "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}, "areaServed": {"@type": "Country", "name": "United Kingdom"}}, {"@type": "ImageObject", "@id": "https://aviteushealthcare.co.uk/#logo", "url": "https://aviteushealthcare.co.uk/images/logo.png", "contentUrl": "https://aviteushealthcare.co.uk/images/logo.png", "caption": "Aviteus Healthcare logo", "width": {"@type": "QuantitativeValue", "value": 454, "unitText": "px"}, "height": {"@type": "QuantitativeValue", "value": 236, "unitText": "px"}}, {"@type": "WebSite", "@id": "https://aviteushealthcare.co.uk/#website", "url": "https://aviteushealthcare.co.uk/", "name": "Aviteus Healthcare", "publisher": {"@id": "https://aviteushealthcare.co.uk/#organisation"}, "inLanguage": "en-GB"}, {"@type": "WebPage", "@id": "https://aviteushealthcare.co.uk/enquiry-problem/#webpage", "url": "https://aviteushealthcare.co.uk/enquiry-problem/", "name": "Your form did not send | Aviteus Healthcare", "description": "Something stopped your form from sending.", "inLanguage": "en-GB", "isPartOf": {"@id": "https://aviteushealthcare.co.uk/#website"}, "about": {"@id": "https://aviteushealthcare.co.uk/#organisation"}, "publisher": {"@id": "https://aviteushealthcare.co.uk/#organisation"}}]}]} />
      <section className="section">
        <div className="container narrow">
          <span className="kicker">Form not sent</span>
          <h1>Sorry, your form did not send.</h1>
          <p className="intro">Nothing has been saved. This usually happens for one of these reasons:</p>
          <ul className="ticks">
            <li>A required field was empty, or an email, phone number or postcode was not in the expected format</li>
            <li>Several forms were sent from the same connection in a short time</li>
            <li>A temporary problem on our side</li>
          </ul>
          <p>Please go back and try again. If it still does not work, contact us directly:</p>
          <div className="btn-row mt-5">
            <a href="tel:+442034888172" className="btn btn--teal btn--lg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" focusable="false"><path d="M5 3h3l2 5-2.5 1.5a11 11 0 0 0 7 7L16 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z" /></svg>020 3488 8172</a>
            <a href="mailto:info@aviteushealthcare.co.uk" className="btn btn--outline btn--lg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 7l9 6 9-6" /></svg>info@aviteushealthcare.co.uk</a>
          </div>
          <p className="mt-6"><Link to="/request-staff/">Request staff form</Link>{" "}·{" "}<Link to="/candidates/register/">Registration form</Link>{" "}·{" "}<Link to="/contact-us/">Contact form</Link></p>
        </div>
      </section>
    </>
  );
}
