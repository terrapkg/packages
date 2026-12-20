let tags = gh_tags("StardustXR/atmosphere");
tags.reverse();
for tag in tags {
    if !tag.contains("-") {
        rpm.version(tag);
        break;
    }
}
