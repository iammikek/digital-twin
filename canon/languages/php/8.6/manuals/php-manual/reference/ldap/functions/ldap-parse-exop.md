<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-parse-exop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_parse_exop

Parse result object from an LDAP extended operation

# Description

    bool ldap_parse_exop(LDAP\Connection $ldap, LDAP\Result $result, [string $response_data = null], [string $response_oid = null])

Parse LDAP extended operation data from result object `result`

# Parameters

`ldap`  

`result`  

`response_data`  
Will be filled by the response data.

`response_oid`  
Will be filled by the response OID.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`ldap_exop`
