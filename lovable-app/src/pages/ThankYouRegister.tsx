// Generated from the approved site copy by tools/html_to_react.py.
// Safe to edit by hand once the site lives in Lovable.
import { Link } from "react-router-dom";
import RefLine from "@/components/RefLine";
import Seo from "@/components/Seo";

export default function ThankYouRegister() {
  return (
    <>
      <Seo title="Thanks for registering | Aviteus Healthcare" description="Thank you. We have your details." path="/thank-you/candidate/" noindex jsonLd={[{"@context": "https://schema.org", "@graph": [{"@type": "EmploymentAgency", "@id": "https://aviteushealthcare.co.uk/#organisation", "name": "Aviteus Healthcare", "legalName": "Aviteus Healthcare Ltd", "url": "https://aviteushealthcare.co.uk/", "logo": {"@id": "https://aviteushealthcare.co.uk/#logo"}, "image": {"@id": "https://aviteushealthcare.co.uk/#logo"}, "description": "Healthcare staffing agency supplying agency nurses, healthcare assistants, senior carers and support workers to care homes, supported living and mental health services.", "telephone": "+44 20 3488 8172", "email": "info@aviteushealthcare.co.uk", "foundingDate": "2021-04-15", "address": {"@type": "PostalAddress", "streetAddress": "Suite 5, 3rd Floor, Alpha House, 296 Kenton Road", "addressLocality": "Harrow", "addressRegion": "London", "postalCode": "HA3 8DD", "addressCountry": "GB"}, "geo": {"@type": "GeoCoordinates", "latitude": 51.586254, "longitude": -0.308263}, "identifier": [{"@type": "PropertyValue", "propertyID": "Companies House company number", "value": "13337393"}, {"@type": "PropertyValue", "propertyID": "ICO registration number", "value": "ZB303299"}], "knowsAbout": ["Agency nursing", "Healthcare assistants", "Support workers", "Care home staffing", "Supported living staffing", "Mental health staffing", "Temporary staffing"], "sameAs": ["https://www.linkedin.com/company/aviteus-healthcare", "https://www.facebook.com/Aviteus-Healthcare-105692805507912", "https://www.instagram.com/aviteus_healthcare/", "https://find-and-update.company-information.service.gov.uk/company/13337393"], "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": "+44 20 3488 8172", "email": "info@aviteushealthcare.co.uk", "availableLanguage": "en-GB", "areaServed": "GB", "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}}, "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}, "areaServed": {"@type": "Country", "name": "United Kingdom"}}, {"@type": "ImageObject", "@id": "https://aviteushealthcare.co.uk/#logo", "url": "https://aviteushealthcare.co.uk/images/logo.png", "contentUrl": "https://aviteushealthcare.co.uk/images/logo.png", "caption": "Aviteus Healthcare logo", "width": {"@type": "QuantitativeValue", "value": 454, "unitText": "px"}, "height": {"@type": "QuantitativeValue", "value": 236, "unitText": "px"}}, {"@type": "WebSite", "@id": "https://aviteushealthcare.co.uk/#website", "url": "https://aviteushealthcare.co.uk/", "name": "Aviteus Healthcare", "publisher": {"@id": "https://aviteushealthcare.co.uk/#organisation"}, "inLanguage": "en-GB"}, {"@type": "WebPage", "@id": "https://aviteushealthcare.co.uk/thank-you/candidate/#webpage", "url": "https://aviteushealthcare.co.uk/thank-you/candidate/", "name": "Thanks for registering | Aviteus Healthcare", "description": "Thank you. We have your details.", "inLanguage": "en-GB", "isPartOf": {"@id": "https://aviteushealthcare.co.uk/#website"}, "about": {"@id": "https://aviteushealthcare.co.uk/#organisation"}, "publisher": {"@id": "https://aviteushealthcare.co.uk/#organisation"}}]}]} />
      <section className="section">
        <div className="container narrow text-center">
          <span className="done-mark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" focusable="false"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg></span>
          <h1>Thanks. We have your details.</h1>
          <RefLine />
          <p className="intro">You will receive a confirmation email shortly. A recruitment consultant will contact you to talk about the work you want and the next steps.</p>
          <p>While you wait, start getting your documents ready. It is the quickest way to your first shift.</p>
          <div className="btn-row center-row mt-5">
            <Link to="/resources/agency-registration-documents/" className="btn btn--primary">Documents you need</Link>
            <a href="https://register.aviteushealthcare.co.uk/" className="btn btn--outline" rel="noopener">Worker portal</a>
          </div>
          <div className="notice mt-6" role="note">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" focusable="false"><path d="M12 3l10 18H2L12 3z" /><path d="M12 10v5M12 18h.01" /></svg>
            <p><strong>We will never ask you to pay a fee.</strong>{" "}If anyone asks you for money in our name, do not pay.</p>
          </div>
        </div>
      </section>
    </>
  );
}
