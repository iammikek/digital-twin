<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_sort

Sort LDAP result entries on the client side

# Description

    bool ldap_sort(resource $link, resource $result, string $sortfilter)

Sort the result of a LDAP search, returned by `ldap_search`.

As this function sorts the returned values on the client side it is possible that you might not get the expected results in case you reach the `sizelimit` either of the server or defined within `ldap_search`.

# Parameters

`link`  
An LDAP resource, returned by `ldap_connect`.

`result`  
An search result identifier, returned by `ldap_search`.

`sortfilter`  
The attribute to use as a key in the sort.

# Return Values

# Changelog

| Version | Description                     |
|---------|---------------------------------|
| 8.0.0   | This function has been removed. |

# Examples

Sorting the result of a search.

<div class="example">

<div class="title">

LDAP sort

</div>

```
     
     <?php
     // $ds is a valid link identifier (see ldap_connect)

     $dn        = 'ou=example,dc=org';
     $filter    = '(|(sn=Doe*)(givenname=John*))';
     $justthese = array('ou', 'sn', 'givenname', 'mail');

     $sr = ldap_search($ds, $dn, $filter, $justthese);

     // Sort
     ldap_sort($ds, $sr, 'sn');

     // Retrieving the data
     $info = ldap_get_entries($ds, $sr);
     
    
```

</div>
