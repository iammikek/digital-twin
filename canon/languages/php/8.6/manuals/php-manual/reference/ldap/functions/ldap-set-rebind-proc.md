<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-set-rebind-proc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_set_rebind_proc

Set a callback function to do re-binds on referral chasing

# Description

    bool ldap_set_rebind_proc(LDAP\Connection $ldap, callable $callback)

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.0   | `callback` is nullable now. |
