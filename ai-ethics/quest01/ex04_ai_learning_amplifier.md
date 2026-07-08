
---

# Phase 1: Wireless Routing Protocols

Wireless routing protocols are rules that determine how data moves between devices in a wireless network. These protocols help devices discover routes and send information efficiently.

## Types of Wireless Routing Protocols

**1. Proactive Routing**
Proactive routing protocols maintain routing tables at all times by constantly updating route information. This approach provides low communication delay because routes are always available. However, it increases routing overhead because updates are sent even when no data is being transmitted.
Proactive routing works best in stable networks with little movement.

**2. Reactive Routing**
Reactive routing protocols create routes only when needed. When a device wants to send data, it first discovers a route to the destination. This reduces routing overhead but increases delay because routes must be found before data can be sent.
Reactive routing works best in highly mobile networks.

**3. Hybrid Routing**
Hybrid routing protocols combine proactive and reactive approaches. Nearby routes are maintained continuously, while distant routes are discovered only when needed. This balances routing overhead and communication delay.
Hybrid routing works well in networks with both static and mobile devices.

---

# Small Scenario (5–10 Devices)

## Scenario Description

A warehouse contains 8 wireless devices:

* 5 static sensors that monitor environmental conditions
* 3 mobile robots that move around the warehouse

The sensors remain in fixed positions, while the robots move frequently throughout the warehouse.

---

## Protocol Choice

**Sensors → Proactive Routing**

* Sensors are stationary and predictable.
* Routes can be maintained continuously.
* Data can be sent with low latency.

**Robots → Reactive Routing**

* Robots move frequently.
* Routes may change often.
* Routes are created only when needed, reducing routing overhead.

---

## Justification

Static nodes benefit from proactive routing because routes are always available, allowing fast and reliable communication. Since the sensors do not move, routing tables remain stable and require fewer updates.

Mobile robots benefit from reactive routing because their movement frequently changes network paths. Creating routes only when needed reduces unnecessary routing overhead and improves efficiency.

This combination works well for a small network where static and mobile devices have different communication needs.

---
# Phase 2: Strategic AI Use
---

## Edge Cases and Considerations

Several factors may affect routing performance in this scenario:

**1. Communication Between Sensors and Robots**
Sensors and robots must communicate with each other. This may require route discovery when robots move out of range.

**2. Route Breaks**
When robots move, existing routes may break and need to be rediscovered, which can cause temporary delays.

**3. Routing Overhead Tradeoff**
Proactive routing provides low delay but increases routing overhead, while reactive routing reduces overhead but increases route discovery time.

**4. Wireless Interference**
Obstacles such as shelves and machinery in the warehouse may weaken wireless signals and affect routing reliability.

**5. Device Failure**
If a sensor or robot goes offline, routes must be updated or rediscovered to maintain communication.

**6. Scalability**
This design works well for a small network of 8 devices, but a larger warehouse network may benefit from a hybrid routing approach.


---

# How It Could Be Better

---

## 1. Consider Hybrid as an Alternative

Even if you keep your design, mention hybrid routing as an option.

Example:

> A hybrid protocol could also be used to support both static and mobile nodes efficiently.

---

## 2. Consider Route Failures

Example:

> Routes may need to be rediscovered when robots move out of range.

---

## 3. Consider Overhead Tradeoff

Example:

> Proactive routing increases routing overhead but provides faster communication.

---

## 4. Consider Scalability

Example:

> The design works well for small networks but may need hybrid routing for larger networks.

---

## Phase 3: Real Application – Smart City Network

### Network Design:

- Components: 1,000 IoT sensors (static), 50 traffic lights (semi-static), 10 emergency vehicles (high mobility).

### Protocol Assignment:

- Sensors → proactive routing (stable, low-latency, predictable data).

- Traffic lights → proactive (semi-static, need continuous connectivity).

- Emergency vehicles → reactive routing (high mobility, routes discovered on-demand).

### Congestion Prevention:

- Prioritize emergency vehicle traffic (QoS).

- Segment network into zones to reduce overall load.

- Hybrid routing prevents unnecessary updates.

- Use local gateways for sensors to aggregate data.

- Implement adaptive monitoring for congestion hotspots.

### Potential Failure Points:

- Node or gateway failure.

- Signal interference in urban areas.

- Overloaded routing tables (for proactive nodes).

- Delays in emergency vehicle communication if congestion is mismanaged.

### Refinement with AI:

- AI can suggest hybrid or adaptive protocols for better efficiency.

- Helps simulate scenarios for failure prediction and congestion management.

### Reflection:
### % human judgment vs. AI contribution
- human judgment 60%
- AI contribution 40%

### Could you defend decisions without AI?
- yes i can

### What will you still remember in 6 months?
- six months from now, I’ll likely remember the principles behind protocol choices, the hybrid approach, congestion principles, and the “think-first-then-AI” learning method, rather than the specific numbers or names of protocols.


### Did AI make you sharper, or think for you?
- Yes, AI makes me sharper