<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-next-attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_next_attribute

Get the next attribute in result

# Description

    string ldap_next_attribute(LDAP\Connection $ldap, LDAP\ResultEntry $entry)

Retrieves the attributes in an entry. The first call to `ldap_next_attribute` is made with the `entry` returned from `ldap_first_attribute`.

# Parameters

`ldap`  

`entry`  

# Return Values

Returns the next attribute in an entry on success and `false` on error.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The unused third parameter `ber_identifier` is no longer accepted. |

# See Also

`ldap_get_attributes`
