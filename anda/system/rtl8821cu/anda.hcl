project pkg {
        arches = ["x86_64"]
    rpm {
        spec = "rtl8821cu-kmod.spec"
    }
   	labels {
		mock = 1
		nightly = 3
	}
}
