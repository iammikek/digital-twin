<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-control-paged-result-response.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_control_paged_result_response

Retrieve the LDAP pagination cookie

# Description

    bool ldap_control_paged_result_response(resource $link, resource $result, [string $cookie], [int $estimated])

Retrieve the pagination information send by the server.

# Parameters

`link`  
An LDAP resource, returned by `ldap_connect`.

`result`  

`cookie`  
An opaque structure sent by the server.

`estimated`  
The estimated number of entries to retrieve.

# Return Values

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.0.0   | This function has been removed.    |
| 7.4.0   | This function has been deprecated. |

# See Also

`ldap_control_paged_result`, [RFC2696 : LDAP Control Extension for Simple Paged Results Manipulation](https://datatracker.ietf.org/doc/html/rfc2696)
