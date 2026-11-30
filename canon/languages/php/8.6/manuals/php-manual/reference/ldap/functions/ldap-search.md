<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-search.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_search

Search LDAP tree

# Description

    LDAP\Result ldap_search(LDAP\Connection $ldap, array $base, array $filter, [array $attributes = []], [int $attributes_only = 0], [int $sizelimit = -1], [int $timelimit = -1], [int $deref = LDAP_DEREF_NEVER], [array $controls = null])

Performs the search for a specified filter on the directory with the scope of `LDAP_SCOPE_SUBTREE`. This is equivalent to searching the entire directory.

# Parameters

`ldap`  

`base`  
The base DN for the directory.

`filter`  
The search filter can be simple or advanced, using boolean operators in the format described in the LDAP documentation (see the [Netscape Directory SDK](https://wiki.mozilla.org/Mozilla_LDAP_SDK_Programmer%27s_Guide/Searching_the_Directory_With_LDAP_C_SDK) or [RFC4515](https://datatracker.ietf.org/doc/html/rfc4515) for full information on filters).

`attributes`  
An array of the required attributes, e.g. `array("mail", "sn", "cn")`. Note that the "dn" is always returned irrespective of which attributes types are requested.

Using this parameter is much more efficient than the default action (which is to return all attributes and their associated values). The use of this parameter should therefore be considered good practice.

`attributes_only`  
Should be set to 1 if only attribute types are wanted. If set to 0 both attributes types and attribute values are fetched which is the default behaviour.

`sizelimit`  
Enables you to limit the count of entries fetched. Setting this to 0 means no limit.

> [!NOTE]
> This parameter can NOT override server-side preset sizelimit. You can set it lower though.
>
> Some directory server hosts will be configured to return no more than a preset number of entries. If this occurs, the server will indicate that it has only returned a partial results set. This also occurs if you use this parameter to limit the count of fetched entries.

`timelimit`  
Sets the number of seconds how long is spend on the search. Setting this to 0 means no limit.

> [!NOTE]
> This parameter can NOT override server-side preset timelimit. You can set it lower though.

`deref`  
Specifies how aliases should be handled during the search. It can be one of the following:

- `LDAP_DEREF_NEVER` - (default) aliases are never dereferenced.

- `LDAP_DEREF_SEARCHING` - aliases should be dereferenced during the search but not when locating the base object of the search.

- `LDAP_DEREF_FINDING` - aliases should be dereferenced when locating the base object but not during the search.

- `LDAP_DEREF_ALWAYS` - aliases should be dereferenced always.

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# Examples

The example below retrieves the organizational unit, surname, given name and email address for all people in "My Company" where the surname or given name contains the substring `$person`. This example uses a boolean filter to tell the server to look for information in more than one attribute.

<div class="example">

<div class="title">

LDAP search

</div>

```
<?php
// $ds is a valid LDAP\Connection instance for a directory server

// $person is all or part of a person's name, eg "Jo"

$dn = "o=My Company, c=US";
$filter="(|(sn=$person*)(givenname=$person*))";
$justthese = array("ou", "sn", "givenname", "mail");

$sr=ldap_search($ds, $dn, $filter, $justthese);

$info = ldap_get_entries($ds, $sr);

echo $info["count"]." entries returned\n";
?>

    
```

</div>
