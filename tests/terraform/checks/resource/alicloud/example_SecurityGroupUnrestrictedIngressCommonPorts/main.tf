resource "alicloud_security_group_rule" "fail_1521" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "1521/1521"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_20" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "20/20"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_23" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "23/23"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_5900" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "5900/5900"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_5500" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "5500/5500"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_80" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "80/80"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_3306" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "3306/3306"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_21" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "21/21"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_25" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "25/25"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_5432" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "5432/5432"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_1434" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "1434/1434"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_1433" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "1433/1433"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_53" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "53/53"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_all_ports" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "1/65535"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}

resource "alicloud_security_group_rule" "fail_low_ports_no_cidr" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "1/1000"
  security_group_id = "sg-example"
}

resource "alicloud_security_group_rule" "pass_restricted_source" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "1/65535"
  security_group_id = "sg-example"
  cidr_ip           = "10.0.0.0/8"
}

resource "alicloud_security_group_rule" "pass_unlisted_port" {
  type              = "ingress"
  ip_protocol       = "tcp"
  policy            = "accept"
  port_range        = "8443/8443"
  security_group_id = "sg-example"
  cidr_ip           = "0.0.0.0/0"
}
