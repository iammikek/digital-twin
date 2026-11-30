<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-first-attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_first_attribute

Return first attribute

# Description

    string ldap_first_attribute(LDAP\Connection $ldap, LDAP\ResultEntry $entry)

Gets the first attribute in the given entry. Remaining attributes are retrieved by calling `ldap_next_attribute` successively.

Similar to reading entries, attributes are also read one by one from a particular entry.

# Parameters

`ldap`  

`entry`  

# Return Values

Returns the first attribute in the entry on success and `false` on error.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The unused third parameter `ber_identifier` is no longer accepted. |

# See Also

`ldap_next_attribute`, `ldap_get_attributes`
