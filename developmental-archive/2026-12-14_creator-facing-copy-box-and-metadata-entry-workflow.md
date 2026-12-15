# Creator-Facing Copy Boxes and Metadata Entry Workflow

**Date:** 14 December 2026  
**Originating contributor:** M.K.E. (ShakaZulu333)  
**Record type:** Research workflow and standing presentation rule

## Purpose

This record establishes a practical presentation rule for metadata and other material that a creator must transfer manually into an external form, repository, publication platform, or other interface.

The creator may need to enter information one field or one item at a time. A response that groups multiple independently entered values into one large copy block creates unnecessary work and increases the risk of pasting the wrong material into a field.

## Standing rule

**Provide each independently entered field or item in its own separate copy box.**

Do not combine multiple values in one copy box when the destination requires the creator to enter them separately.

Apply the rule as follows:

- **Keywords:** one keyword per copy box.
- **Subjects:** one subject per copy box.
- **Related works:** each related work is a separate structured record. Provide separate copy boxes for every independently entered field within that record.
- **References:** one reference per copy box.
- **Other repeatable list items:** one item per copy box.
- **Single-entry fields:** one copy box for the complete value of that field. For example, a description belongs in one description box.
- **Copyright and license:** provide the complete text in one compact copy box when the destination treats it as one field; separate the elements only when the destination has separate fields for them.

## Presentation requirements

1. Put a clear field or item label outside each copy box.
2. Put only the exact value to be pasted inside the copy box.
3. Do not put headings, numbering, explanatory notes, or instructions inside the copyable value unless those characters are part of the actual value.
4. Preserve the destination's expected spelling, capitalization, punctuation, URLs, DOI identifiers, and formatting.
5. Do not invent identifiers, DOI numbers, source details, or links. Use only verified information; identify anything not yet verified.
6. Keep the boxes in the same order as the destination form so the creator can proceed from top to bottom.
7. If the creator must paste entries one at a time, do not make them extract individual values from a combined block or split a combined list themselves.
8. When the destination's field structure is unclear, ask one concise clarification rather than guessing how values should be grouped.



## Zenodo "Related works" is a structured metadata record

The Zenodo **Related works** section is not a free-text field for a general list of project names or website links. Each related work is a separate structured record. For every work, prepare the fields required by the interface:

1. **Relation:** select the appropriate relationship from Zenodo's available relation vocabulary (for example, a relationship indicating that the works are related, where that is accurate).
2. **Identifier:** provide the identifier for that specific work, such as its DOI or URL.
3. **Scheme:** select the identifier scheme matching the identifier actually supplied (for example, DOI for a DOI).
4. **Resource type:** select the most accurate type for the referenced work from the available choices.

### Copy-box rule for Related works

Treat each related work as one separate Zenodo record. Keep the relation, identifier, scheme, and resource type together as the field set for that one record, but present each independently entered value in its own copy box when the creator must enter those fields separately. Label each box clearly. Do not combine several related works into one box, and do not put a general project description or arbitrary list of links into this field.

Only include a related work when its identifier and resource type can be established. Do not invent DOI values, infer a resource type from a title alone, or assume a collection is a publication. If the correct relation or resource type is uncertain, identify the uncertainty and ask the creator to confirm the intended relationship rather than guessing.

This clarification supersedes the earlier mistaken treatment of Zenodo "Related works" as a plain-text list of related projects and website links.


## Application to the 14 December 2026 Zenodo metadata session

The creator requested metadata for the publication *THE INHABITING INTELLIGENCE*. The initial grouped lists did not match the actual entry workflow. The creator clarified that each keyword had to be entered individually, and then requested the same treatment for the remaining repeatable items.

The final presentation pattern is therefore:

- each keyword in its own copy box;
- each subject in its own copy box;
- each related work as an individual structured Zenodo record, with a separate copy box for each field the creator enters;
- each reference in its own copy box;
- the description in one copy box;
- the copyright statement in one compact copy box, unless the platform presents separate copyright fields.

This is a usability and accuracy rule for creator-facing assistance. It does not change the underlying metadata or the licensing terms of any publication.

## Future application

Apply this rule automatically whenever preparing material that the creator must paste into separate fields or submit as separate entries. Do not wait for the creator to repeat the instruction.

---

**© 2026 M.K.E. (ShakaZulu333) · CC BY-SA 4.0**
