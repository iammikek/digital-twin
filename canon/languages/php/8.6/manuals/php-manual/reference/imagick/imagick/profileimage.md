<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/profileimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::profileImage

Adds or removes a profile from an image

# Description

    bool Imagick::profileImage(string $name, [string $profile])

Adds or removes a ICC, IPTC, or generic profile from an image. If the `profile` is `null`, it is removed from the image rather than added.

To remove every single profile from the image use `'*'` as the `name` and `null` for the `profile`.

# Parameters

`name`  
The profile name.

`profile`  
The profile data. If `null`, the specified profile will be deleted.

# Return Values

# Errors/Exceptions
