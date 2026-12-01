// Generated from the approved site copy by tools/html_to_react.py.
// Safe to edit by hand once the site lives in Lovable.
import { Link } from "react-router-dom";
import Seo from "@/components/Seo";

export default function NotFound() {
  return (
    <>
      <Seo title="Page not found | Aviteus Healthcare" description="This page has moved or no longer exists." path="/404/" noindex jsonLd={[{"@context": "https://schema.org", "@graph": [{"@type": "EmploymentAgency", "@id": "https://aviteushealthcare.co.uk/#organisation", "name": "Aviteus Healthcare", "legalName": "Aviteus Healthcare Ltd", "url": "https://aviteushealthcare.co.uk/", "logo": {"@id": "https://aviteushealthcare.co.uk/#logo"}, "image": {"@id": "https://aviteushealthcare.co.uk/#logo"}, "description": "Healthcare staffing agency supplying agency nurses, healthcare assistants, senior carers and support workers to care homes, supported living and mental health services.", "telephone": "+44 20 3488 8172", "email": "info@aviteushealthcare.co.uk", "foundingDate": "2021-04-15", "address": {"@type": "PostalAddress", "streetAddress": "Suite 5, 3rd Floor, Alpha House, 296 Kenton Road", "addressLocality": "Harrow", "addressRegion": "London", "postalCode": "HA3 8DD", "addressCountry": "GB"}, "geo": {"@type": "GeoCoordinates", "latitude": 51.586254, "longitude": -0.308263}, "identifier": [{"@type": "PropertyValue", "propertyID": "Companies House company number", "value": "13337393"}, {"@type": "PropertyValue", "propertyID": "ICO registration number", "value": "ZB303299"}], "knowsAbout": ["Agency nursing", "Healthcare assistants", "Support workers", "Care home staffing", "Supported living staffing", "Mental health staffing", "Temporary staffing"], "sameAs": ["https://www.linkedin.com/company/aviteus-healthcare", "https://www.facebook.com/Aviteus-Healthcare-105692805507912", "https://www.instagram.com/aviteus_healthcare/", "https://find-and-update.company-information.service.gov.uk/company/13337393"], "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": "+44 20 3488 8172", "email": "info@aviteushealthcare.co.uk", "availableLanguage": "en-GB", "areaServed": "GB", "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}}, "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}, "areaServed": {"@type": "Country", "name": "United Kingdom"}}, {"@type": "ImageObject", "@id": "https://aviteushealthcare.co.uk/#logo", "url": "https://aviteushealthcare.co.uk/images/logo.png", "contentUrl": "https://aviteushealthcare.co.uk/images/logo.png", "caption": "Aviteus Healthcare logo", "width": {"@type": "QuantitativeValue", "value": 454, "unitText": "px"}, "height": {"@type": "QuantitativeValue", "value": 236, "unitText": "px"}}, {"@type": "WebSite", "@id": "https://aviteushealthcare.co.uk/#website", "url": "https://aviteushealthcare.co.uk/", "name": "Aviteus Healthcare", "publisher": {"@id": "https://aviteushealthcare.co.uk/#organisation"}, "inLanguage": "en-GB"}, {"@type": "WebPage", "@id": "https://aviteushealthcare.co.uk/404/#webpage", "url": "https://aviteushealthcare.co.uk/404/", "name": "Page not found | Aviteus Healthcare", "description": "This page has moved or no longer exists.", "inLanguage": "en-GB", "isPartOf": {"@id": "https://aviteushealthcare.co.uk/#website"}, "about": {"@id": "https://aviteushealthcare.co.uk/#organisation"}, "publisher": {"@id": "https://aviteushealthcare.co.uk/#organisation"}}]}]} />
      <section className="section">
        <div className="container narrow text-center">
          <span className="kicker">Page not found</span>
          <h1>Sorry, we cannot find that page.</h1>
          <p className="intro">It may have moved. Where would you like to go?</p>
          <div className="btn-row center-row">
            <Link to="/request-staff/" className="btn btn--primary btn--lg">I need staff</Link>
            <Link to="/candidates/" className="btn btn--outline btn--lg">I want work</Link>
          </div>
          <p className="mt-5">Or call{" "}<a href="tel:+442034888172">020 3488 8172</a></p>
        </div>
      </section>
    </>
  );
}
