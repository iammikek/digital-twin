<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-8859-to-t61.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_8859_to_t61

Translate 8859 characters to t61 characters

# Description

    string ldap_8859_to_t61(string $value)

Translate `ISO-8859` characters to `t61` characters.

This function is useful if you have to talk to a legacy `LDAPv2` server.

# Parameters

`value`  
The text to be translated.

# Return Values

Return the `t61` translation of `value`, .

# See Also

`ldap_t61_to_8859`
