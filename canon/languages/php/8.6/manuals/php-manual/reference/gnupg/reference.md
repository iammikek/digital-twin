<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/reference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

This extension makes use of the keyring of the current user. This keyring is normally located in ~/.gnupg/. To specify a custom location, store the path to the keyring in the environment variable GNUPGHOME. See [putenv](#function.putenv) for more information how to do this.

Some functions require the specification of a key. This specification can be anything that refers to a unique key (userid, key-id, fingerprint, ...). This documentation uses the fingerprint in all examples.

> [!NOTE]
> As alternative to the explicitly documented functions using `resource`s, you can also use an object-oriented style using `gnupg` objects.
