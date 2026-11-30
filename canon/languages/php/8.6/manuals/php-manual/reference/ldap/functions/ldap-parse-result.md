<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-parse-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_parse_result

Extract information from result

# Description

    bool ldap_parse_result(LDAP\Connection $ldap, LDAP\Result $result, int $error_code, [string $matched_dn = null], [string $error_message = null], [array $referrals = null], [array $controls = null])

Parses an LDAP search result.

# Parameters

`ldap`  

`result`  

`error_code`  
A reference to a variable that will be set to the LDAP error code in the result, or `0` if no error occurred.

`matched_dn`  
A reference to a variable that will be set to a matched DN if one was recognised within the request, otherwise it will be set to an empty string.

`error_message`  
A reference to a variable that will be set to the LDAP error message in the result, or an empty string if no error occurred.

`referrals`  
A reference to a variable that will be set to an `array` set to all of the referral strings in the result, or an empty array if no referrals were returned.

`controls`  
An `array` of LDAP Controls which have been sent with the response.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# Examples

<div class="example">

<div class="title">

`ldap_parse_result` example

</div>

```
     
<?php
$result = ldap_search($ldap, "cn=userref,dc=my-domain,dc=com", "(cn=user*)");
$errcode = $dn = $errmsg = $refs =  null;
if (ldap_parse_result($ldap, $result, $errcode, $dn, $errmsg, $refs)) {
    // do something with $errcode, $dn, $errmsg and $refs
}
?>
     
    
```

</div>

# See Also

ldap_err2str

ldap_error

ldap_parse_exop
