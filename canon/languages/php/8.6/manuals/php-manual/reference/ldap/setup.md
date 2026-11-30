<!-- Source: PHP Documentation, php/doc-en, reference/ldap/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

You will need to get and compile LDAP client libraries from either [OpenLDAP](https://www.openldap.org/software/download/) or [Bind9.net](http://www.bind9.net/download-openldap/) in order to compile PHP with LDAP support. For PHP 5.6 or newer you will need OpenLDAP 2.4 or newer.

## Resource Types

Prior to PHP 8.1.0, most LDAP functions operate on or return resources (e.g. `ldap_connect` returns a positive LDAP link identifier required by most LDAP functions).
