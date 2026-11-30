<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-free-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_free_result

Free result memory

# Description

    bool ldap_free_result(LDAP\Result $result)

Frees up the memory allocated internally to store the result. All result memory will be automatically freed when the script terminates.

Typically all the memory allocated for the LDAP result gets freed at the end of the script. In case the script is making successive searches which return large result sets, `ldap_free_result` could be called to keep the runtime memory usage by the script low.

# Parameters

`result`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
