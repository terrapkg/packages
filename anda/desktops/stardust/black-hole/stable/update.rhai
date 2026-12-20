let tags = gh_tags("StardustXR/black-hole");
tags.reverse();
for tag in tags {
    if !tag.contains("-") {
        rpm.version(tag);
        break;
    }
}
