<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-exop-sync.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_exop_sync

Performs an extended operation

# Description

    LDAP\Result ldap_exop_sync(LDAP\Connection $ldap, string $request_oid, [string $request_data = null], [array $controls = null], [string $response_data = null], [string $response_oid = null])

Performs an extended operation on the specified `ldap` with `request_oid` the OID of the operation and `request_data` the data.

# Parameters

`ldap`  

`request_oid`  
The extended operation request OID. Can be one of the `LDAP_EXOP_*` constants, or a string with the OID of the operation.

`request_data`  
The extended operation request data. May be `null` for some operations like `LDAP_EXOP_WHO_AM_I`, may also need to be BER encoded.

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

`response_data`  
Will be filled with the extended operation response data if provided. If not provided `ldap_parse_exop` may be used on the result object later to get this data.

`response_oid`  
Will be filled with the response OID if provided, usually equal to the request OID.

# Return Values

Returns `true` on success or `false` on error. The operation is always performed synchronously, so no result object is returned.

# See Also

ldap_exop

ldap_exop_whoami

ldap_exop_refresh

ldap_exop_passwd

ldap_parse_result

ldap_parse_exop
